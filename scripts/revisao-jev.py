"""Revisao de pre-envio de mensagens via modelo de decisao Jev (System One).

Le a rubrica de perguntas (tipo noul), monta um pedido systemone com o
rascunho como state, chama o endpoint de decisao via HTTP e imprime o
veredito, uma linha por pergunta. Uso tipico antes de enviar ao humano
uma mensagem decisoria:

    python scripts/revisao-jev.py --rascunho msg.md \
        [--ultima-fala fala.md] [--objetivo "texto"]

Configure as tres variaveis de ambiente obrigatorias, sem defaults:
REV_JEV_API_KEY (chave), REV_JEV_ENDPOINT (endpoint de decisao) e
REV_JEV_MODEL (modelo). O script nao presume um provedor e nunca imprime
a chave nem o header de autorizacao.

Sem alguma variavel obrigatoria, ou com erro de rede/HTTP/resposta, imprime
"REVISAO INDISPONIVEL: <motivo>" e sai com exit code 2. Com veredito
(aprovado ou revisar), sai com exit code 0. Cada revisao e acrescentada
ao log JSONL em ~/.local/state/opencode/revisao-jev.jsonl (override
padrao XDG via XDG_STATE_HOME).

Faixas: pergunta critica reprova abaixo de piso (padrao: igual ao corte), vira
aviso entre piso e corte e aprova em corte ou mais. Quando a pergunta
sintese_presente recebe 0.7 ou mais, a nota de volume_adequado sobe para no
minimo 0.7.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

JEV_TIMEOUT_S = 15
ENVS_OBRIGATORIAS = (
    "REV_JEV_API_KEY",
    "REV_JEV_ENDPOINT",
    "REV_JEV_MODEL",
)

CORTE_PADRAO = 0.7
PERGUNTA_VOLUME = "volume_adequado"
PERGUNTA_SINTESE = "sintese_presente"
CREDITO_SINTESE = 0.7

SAIDA_CODE = 0
INDISPONIVEL_CODE = 2

# O Cloudflare do endpoint bloqueia o User-Agent default do urllib
# (error code: 1010); o script se identifica com User-Agent proprio.
USER_AGENT = "revisao-jev/0.1"


@dataclass(frozen=True)
class LinhaPergunta:
    """Resultado de uma pergunta da rubrica contra o rascunho."""

    id_pergunta: str
    probabilidade: float
    corte: float
    piso: float
    critica: bool
    aprovada: bool


def _analisar_argumentos(argv: list[str] | None) -> argparse.Namespace:
    rubrica_padrao = Path(__file__).resolve().parent / "revisao-jev-rubrica.json"
    parser = argparse.ArgumentParser(
        description="Revisa um rascunho de mensagem via modelo de decisao Jev."
    )
    parser.add_argument(
        "--rascunho",
        type=Path,
        required=True,
        help="arquivo com o rascunho da mensagem (obrigatorio)",
    )
    parser.add_argument(
        "--ultima-fala",
        type=Path,
        help="arquivo com a ultima fala do humano (opcional)",
    )
    parser.add_argument(
        "--objetivo",
        help="objetivo da mensagem em texto livre (opcional)",
    )
    parser.add_argument(
        "--rubrica",
        type=Path,
        default=rubrica_padrao,
        help=(
            "caminho da rubrica JSON "
            "(padrao: revisao-jev-rubrica.json junto do script)"
        ),
    )
    return parser.parse_args(argv)


def _caminho_log() -> Path:
    base = os.environ.get("XDG_STATE_HOME")
    if base:
        return Path(base) / "opencode" / "revisao-jev.jsonl"
    return Path.home() / ".local" / "state" / "opencode" / "revisao-jev.jsonl"


def _resolver_configuracao() -> tuple[tuple[str, str, str] | None, list[str]]:
    """Devolve endpoint, chave, modelo e os nomes de envs ausentes."""

    configuracao = tuple(os.environ.get(nome) for nome in ENVS_OBRIGATORIAS)
    faltantes = [
        nome
        for nome, valor in zip(ENVS_OBRIGATORIAS, configuracao)
        if not valor
    ]
    if faltantes:
        return None, faltantes
    chave, endpoint, modelo = configuracao
    return (endpoint, chave, modelo), []


def _carregar_rubrica(caminho: Path) -> list[dict[str, Any]]:
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    perguntas = dados.get("perguntas") if isinstance(dados, dict) else None
    if not isinstance(perguntas, list) or not perguntas:
        raise ValueError("nenhuma pergunta na rubrica")
    for pergunta in perguntas:
        if not isinstance(pergunta, dict):
            raise ValueError("pergunta da rubrica nao e objeto")
        if not isinstance(pergunta.get("id"), str) or not pergunta["id"]:
            raise ValueError("pergunta sem id")
        if (
            not isinstance(pergunta.get("instructions"), str)
            or not pergunta["instructions"]
        ):
            raise ValueError(f"pergunta sem instructions: {pergunta.get('id', '?')}")
    return perguntas


def _montar_payload(
    modelo: str,
    rascunho: str,
    ultima_fala: str | None,
    objetivo: str | None,
    perguntas: list[dict[str, Any]],
) -> dict[str, Any]:
    state: dict[str, str] = {"draft": rascunho}
    if ultima_fala:
        state["last_user_message"] = ultima_fala
    if objetivo:
        state["goal"] = objetivo
    questions = {
        pergunta["id"]: {
            "type": "noul",
            "instructions": pergunta["instructions"],
        }
        for pergunta in perguntas
    }
    return {"model": modelo, "state": state, "questions": questions}


def postar_payload(
    endpoint: str, chave: str, payload: dict[str, Any]
) -> dict[str, Any]:
    requisicao = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {chave}",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    with urllib.request.urlopen(requisicao, timeout=JEV_TIMEOUT_S) as resposta:
        return json.loads(resposta.read().decode("utf-8"))


def _extrair_probabilidades(
    resposta: dict[str, Any], perguntas: list[dict[str, Any]]
) -> dict[str, float] | None:
    respostas = resposta.get("answers") if isinstance(resposta, dict) else None
    if not isinstance(respostas, dict):
        return None
    probabilidades: dict[str, float] = {}
    for pergunta in perguntas:
        item = respostas.get(pergunta["id"])
        valor = item.get("noul") if isinstance(item, dict) else None
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            return None
        probabilidades[pergunta["id"]] = float(valor)
    return probabilidades


def _aplicar_credito_da_sintese(
    perguntas: list[dict[str, Any]], probabilidades: dict[str, float]
) -> dict[str, float]:
    probabilidades_com_credito = probabilidades.copy()
    ids_perguntas = {pergunta["id"] for pergunta in perguntas}
    if (
        {PERGUNTA_VOLUME, PERGUNTA_SINTESE} <= ids_perguntas
        and probabilidades[PERGUNTA_SINTESE] >= CREDITO_SINTESE
    ):
        probabilidades_com_credito[PERGUNTA_VOLUME] = max(
            probabilidades[PERGUNTA_VOLUME], CREDITO_SINTESE
        )
    return probabilidades_com_credito


def _avaliar(
    perguntas: list[dict[str, Any]], probabilidades: dict[str, float]
) -> tuple[list[LinhaPergunta], list[str], list[str]]:
    probabilidades = _aplicar_credito_da_sintese(perguntas, probabilidades)
    linhas: list[LinhaPergunta] = []
    criticos_reprovados: list[str] = []
    avisos: list[str] = []
    for pergunta in perguntas:
        id_pergunta = pergunta["id"]
        corte = float(pergunta.get("corte", CORTE_PADRAO))
        critica = bool(pergunta.get("critica", False))
        piso = corte
        if critica:
            piso = float(pergunta.get("piso", corte))
        aprovada = probabilidades[id_pergunta] >= corte
        if not aprovada:
            if critica and probabilidades[id_pergunta] < piso:
                criticos_reprovados.append(id_pergunta)
            else:
                avisos.append(id_pergunta)
        linhas.append(
            LinhaPergunta(
                id_pergunta,
                probabilidades[id_pergunta],
                corte,
                piso,
                critica,
                aprovada,
            )
        )
    return linhas, criticos_reprovados, avisos


def _formatar_corte(corte: float) -> str:
    return f"{corte:g}"


def _linha_de_saida(linha: LinhaPergunta) -> str:
    if linha.aprovada:
        estado = "APROVADO"
    elif linha.critica and linha.probabilidade >= linha.piso:
        estado = "AVISO"
    else:
        estado = "REPROVADO"
    return (
        f"{linha.id_pergunta} {linha.probabilidade:.2f} "
        f"{_formatar_corte(linha.corte)} {estado}"
    )


def _linha_veredito(criticos_reprovados: list[str], avisos: list[str]) -> str:
    if not criticos_reprovados and not avisos:
        return "VEREDITO: APROVADO"
    if not criticos_reprovados:
        return "VEREDITO: APROVADO (avisos: " + ", ".join(avisos) + ")"
    criterios = criticos_reprovados + [
        f"aviso: {id_pergunta}" for id_pergunta in avisos
    ]
    return "VEREDITO: REVISAR (criterios: " + ", ".join(criterios) + ")"


def _registrar_log(
    endpoint: str,
    modelo: str,
    linhas: list[LinhaPergunta],
    veredito: str,
) -> None:
    registro = {
        "data": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "modelo": modelo,
        "endpoint": endpoint,
        "perguntas": {
            linha.id_pergunta: round(linha.probabilidade, 4) for linha in linhas
        },
        "veredito": veredito,
    }
    caminho = _caminho_log()
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with caminho.open("a", encoding="utf-8") as arquivo:
        arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")


def _motivo_curto(erro: Exception) -> str:
    detalhe = getattr(erro, "reason", None) or str(erro)
    return str(detalhe) or type(erro).__name__


def _falhar(motivo: str) -> int:
    print(f"REVISAO INDISPONIVEL: {motivo}")
    return INDISPONIVEL_CODE


def main(argv: list[str] | None = None) -> int:
    args = _analisar_argumentos(argv)

    try:
        rascunho = args.rascunho.read_text(encoding="utf-8")
    except OSError as erro:
        return _falhar(f"rascunho ilegivel: {_motivo_curto(erro)}")

    ultima_fala: str | None = None
    if args.ultima_fala is not None:
        try:
            ultima_fala = args.ultima_fala.read_text(encoding="utf-8")
        except OSError as erro:
            return _falhar(f"ultima fala ilegivel: {_motivo_curto(erro)}")

    try:
        perguntas = _carregar_rubrica(args.rubrica)
    except (OSError, json.JSONDecodeError, ValueError) as erro:
        return _falhar(f"rubrica invalida: {_motivo_curto(erro)}")

    configuracao, envs_faltantes = _resolver_configuracao()
    if configuracao is None:
        return _falhar(
            "envs obrigatorias ausentes: " + ", ".join(envs_faltantes)
        )
    endpoint, chave, modelo = configuracao

    payload = _montar_payload(modelo, rascunho, ultima_fala, args.objetivo, perguntas)
    try:
        resposta = postar_payload(endpoint, chave, payload)
    except urllib.error.HTTPError as erro:
        return _falhar(f"HTTP {erro.code}")
    except http.client.HTTPException as erro:
        return _falhar(f"falha HTTP: {_motivo_curto(erro)}")
    except (urllib.error.URLError, TimeoutError, OSError) as erro:
        return _falhar(f"falha de rede: {_motivo_curto(erro)}")
    except json.JSONDecodeError as erro:
        return _falhar(f"resposta invalida: {_motivo_curto(erro)}")

    probabilidades = _extrair_probabilidades(resposta, perguntas)
    if probabilidades is None:
        return _falhar("resposta invalida")

    linhas, criticos_reprovados, avisos = _avaliar(perguntas, probabilidades)
    for linha in linhas:
        print(_linha_de_saida(linha))
    veredito = _linha_veredito(criticos_reprovados, avisos)
    print(veredito)

    try:
        _registrar_log(endpoint, modelo, linhas, veredito)
    except OSError as erro:
        print(
            f"AVISO: falha ao registrar log JSONL: {_motivo_curto(erro)}",
            file=sys.stderr,
        )
    return SAIDA_CODE


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
