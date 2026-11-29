"""Revisao de pre-envio de mensagens via modelo de decisao Jev (System One).

Le a rubrica de perguntas (tipo noul), monta um pedido systemone com o
rascunho como state, chama o endpoint de decisao via HTTP e imprime o
veredito, uma linha por pergunta. Uso tipico antes de enviar ao humano
uma mensagem decisoria:

    python scripts/revisao-jev.py --rascunho msg.md \
        [--ultima-fala fala.md] [--objetivo "texto"]

Rotas de credencial, em ordem de preferencia:
  1. Console do OpenCode: env OPENCODE_API_KEY ou entrada "opencode" do
     auth.json, contra ENDPOINT_CONSOLE (modelo padrao jev-1.13-free).
  2. API do Go: env OPENCODE_GO_API_KEY ou entrada "opencode-go" do
     mesmo auth.json, contra ENDPOINT_GO (modelo padrao jev-1.14).
  3. TypeSafe direta: env TYPESAFE_API_KEY contra ENDPOINT_TYPESAFE
     (modelo padrao jev-1.14).

O auth.json do OpenCode guarda credenciais por provedor num objeto cujas
chaves sao nomes de provedor; cada entrada tem o formato
{"type": "api", "key": "<chave do provedor>"}. O caminho resolve como
$XDG_DATA_HOME/opencode/auth.json ou, sem o override,
~/.local/share/opencode/auth.json em todas as plataformas (inclusive o
Windows: o OpenCode usa o mesmo caminho XDG relativo ao perfil, sem
caso especial em %APPDATA%). Este script le apenas o campo "key" das
entradas conhecidas e nunca imprime chave nem header de autorizacao.

Sem credencial, ou com erro de rede/HTTP/resposta, imprime
"REVISAO INDISPONIVEL: <motivo>" e sai com exit code 2. Com veredito
(aprovado ou revisar), sai com exit code 0. Cada revisao e acrescentada
ao log JSONL em ~/.local/state/opencode/revisao-jev.jsonl (override
padrao XDG via XDG_STATE_HOME).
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

ENDPOINT_CONSOLE = "https://opencode.ai/inference/systemone/v1/systemone"
ENDPOINT_GO = "https://opencode.ai/inference/go/systemone/v1/systemone"
ENDPOINT_TYPESAFE = "https://api.typesafe.ai/v1/systemone"

MODELO_PADRAO_CONSOLE = "jev-1.13-free"
MODELO_PADRAO_OUTRAS_ROTAS = "jev-1.14"

CORTE_PADRAO = 0.7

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
        help="caminho da rubrica JSON (padrao: revisao-jev-rubrica.json junto do script)",
    )
    return parser.parse_args(argv)


def _caminho_auth_json() -> Path:
    base = os.environ.get("XDG_DATA_HOME")
    if base:
        return Path(base) / "opencode" / "auth.json"
    return Path.home() / ".local" / "share" / "opencode" / "auth.json"


def _chave_auth_json(entrada_provedor: str) -> str | None:
    caminho = _caminho_auth_json()
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    registro = dados.get(entrada_provedor) if isinstance(dados, dict) else None
    chave = registro.get("key") if isinstance(registro, dict) else None
    return chave if isinstance(chave, str) and chave else None


def _caminho_log() -> Path:
    base = os.environ.get("XDG_STATE_HOME")
    if base:
        return Path(base) / "opencode" / "revisao-jev.jsonl"
    return Path.home() / ".local" / "state" / "opencode" / "revisao-jev.jsonl"


def _resolver_rota() -> tuple[str, str, str] | None:
    """Devolve (endpoint, chave, modelo padrao) da primeira rota com credencial."""

    chave = os.environ.get("OPENCODE_API_KEY") or _chave_auth_json("opencode")
    if chave:
        return ENDPOINT_CONSOLE, chave, MODELO_PADRAO_CONSOLE
    chave = os.environ.get("OPENCODE_GO_API_KEY") or _chave_auth_json("opencode-go")
    if chave:
        return ENDPOINT_GO, chave, MODELO_PADRAO_OUTRAS_ROTAS
    chave = os.environ.get("TYPESAFE_API_KEY")
    if chave:
        return ENDPOINT_TYPESAFE, chave, MODELO_PADRAO_OUTRAS_ROTAS
    return None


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


def _avaliar(
    perguntas: list[dict[str, Any]], probabilidades: dict[str, float]
) -> tuple[list[LinhaPergunta], list[str], list[str]]:
    linhas: list[LinhaPergunta] = []
    criticos_reprovados: list[str] = []
    avisos: list[str] = []
    for pergunta in perguntas:
        id_pergunta = pergunta["id"]
        corte = float(pergunta.get("corte", CORTE_PADRAO))
        aprovada = probabilidades[id_pergunta] >= corte
        if not aprovada:
            if pergunta.get("critica", False):
                criticos_reprovados.append(id_pergunta)
            else:
                avisos.append(id_pergunta)
        linhas.append(
            LinhaPergunta(id_pergunta, probabilidades[id_pergunta], corte, aprovada)
        )
    return linhas, criticos_reprovados, avisos


def _formatar_corte(corte: float) -> str:
    return f"{corte:g}"


def _linha_de_saida(linha: LinhaPergunta) -> str:
    estado = "APROVADO" if linha.aprovada else "REPROVADO"
    return (
        f"{linha.id_pergunta} {linha.probabilidade:.2f} "
        f"{_formatar_corte(linha.corte)} {estado}"
    )


def _linha_veredito(criticos_reprovados: list[str], avisos: list[str]) -> str:
    if not criticos_reprovados:
        return "VEREDITO: APROVADO"
    criterios = criticos_reprovados + [f"aviso: {id_pergunta}" for id_pergunta in avisos]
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

    rota = _resolver_rota()
    if rota is None:
        return _falhar(
            "nenhuma credencial em OPENCODE_API_KEY, auth.json (opencode), "
            "OPENCODE_GO_API_KEY, auth.json (opencode-go) ou TYPESAFE_API_KEY"
        )
    endpoint, chave, modelo_padrao = rota
    modelo = os.environ.get("REV_JEV_MODEL") or modelo_padrao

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
