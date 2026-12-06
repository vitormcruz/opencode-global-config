"""Testes do script de revisao de pre-envio via Jev (scripts/revisao-jev.py).

Todos os testes unitarios mockam o cliente HTTP do script (`postar_payload`):
nenhuma chamada de rede acontece fora do teste de integracao. A fixture
autouse `isolated_home` (tests/conftest.py) redireciona HOME para o log JSONL.
"""

from __future__ import annotations

import http.client
import importlib.util
import json
import os
import sys
import urllib.error
from pathlib import Path
from typing import Any

import pytest

RAIZ_REPO = Path(__file__).resolve().parents[2]
CAMINHO_SCRIPT = RAIZ_REPO / "scripts" / "revisao-jev.py"
CAMINHO_RUBRICA = RAIZ_REPO / "scripts" / "revisao-jev-rubrica.json"

ENDPOINT_TESTE = "https://provedor.exemplo.test/v1/decisao"
MODELO_TESTE = "jev-teste"

CHAVE_FICTICIA = "chave-de-teste-nao-real-123"

ENV_CREDENCIAIS = [
    "REV_JEV_API_KEY",
    "REV_JEV_ENDPOINT",
    "REV_JEV_MODEL",
]
ENV_CAMINHOS = ["XDG_STATE_HOME"]


def _carregar_script() -> Any:
    spec = importlib.util.spec_from_file_location("revisao_jev", CAMINHO_SCRIPT)
    modulo = importlib.util.module_from_spec(spec)
    # dataclass com annotations postergadas consulta sys.modules pelo nome
    # do modulo durante o exec_module.
    sys.modules[spec.name] = modulo
    spec.loader.exec_module(modulo)
    return modulo


jev = _carregar_script()

RUBRICA_MINIMA = {
    "perguntas": [
        {
            "id": "criterio_critico",
            "instructions": "Is the draft self-contained for the reader?",
            "criteria": {"true": "yes case", "false": "no case"},
            "corte": 0.7,
            "critica": True,
        },
        {
            "id": "criterio_aviso",
            "instructions": "Does the draft end with a one-line summary?",
            "criteria": {"true": "yes case", "false": "no case"},
            "corte": 0.7,
            "critica": False,
        },
    ]
}

RUBRICA_FAIXAS = {
    "perguntas": [
        {
            "id": "criterio_critico",
            "instructions": "Is the draft self-contained for the reader?",
            "criteria": {"true": "yes case", "false": "no case"},
            "piso": 0.5,
            "corte": 0.6,
            "critica": True,
        },
        {
            "id": "criterio_aviso",
            "instructions": "Does the draft start with a one-line summary?",
            "criteria": {"true": "yes case", "false": "no case"},
            "corte": 0.7,
            "critica": False,
        },
    ]
}

RUBRICA_CREDITO = {
    "perguntas": [
        {
            "id": "volume_adequado",
            "instructions": "Is the draft short enough?",
            "criteria": {"true": "yes case", "false": "no case"},
            "piso": 0.5,
            "corte": 0.6,
            "critica": True,
        },
        {
            "id": "sintese_presente",
            "instructions": "Does the draft start with a one-line summary?",
            "criteria": {"true": "yes case", "false": "no case"},
            "corte": 0.7,
            "critica": False,
        },
    ]
}


@pytest.fixture(autouse=True)
def ambiente_sem_credenciais(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Remove credenciais e overrides de caminho herdados do ambiente.

    Nao roda nos testes de integracao: eles precisam da credencial real
    exportada no ambiente para a chamada HTTP verdadeira.
    """

    if "integration" in request.keywords:
        return
    for nome in ENV_CREDENCIAIS + ENV_CAMINHOS:
        monkeypatch.delenv(nome, raising=False)


class _ControleHttp:
    """Substituto de `postar_payload`: captura chamadas e devolve resposta."""

    def __init__(self) -> None:
        self.chamadas: list[dict[str, Any]] = []
        self.resposta: Any = {}

    def definir_resposta(self, resposta: dict[str, Any]) -> None:
        self.resposta = resposta

    def falhar_com(self, erro: Exception) -> None:
        self.resposta = erro

    def postar(
        self, endpoint: str, chave: str, payload: dict[str, Any]
    ) -> dict[str, Any]:
        self.chamadas.append(
            {"endpoint": endpoint, "chave": chave, "payload": payload}
        )
        if isinstance(self.resposta, Exception):
            raise self.resposta
        return self.resposta


@pytest.fixture
def controle_http(monkeypatch: pytest.MonkeyPatch) -> _ControleHttp:
    controle = _ControleHttp()
    monkeypatch.setattr(jev, "postar_payload", controle.postar)
    return controle


@pytest.fixture
def credencial_jev(monkeypatch: pytest.MonkeyPatch) -> None:
    """Configura as envs genéricas para testes de fluxo que chegam ao HTTP."""

    monkeypatch.setenv("REV_JEV_API_KEY", CHAVE_FICTICIA)
    monkeypatch.setenv("REV_JEV_ENDPOINT", ENDPOINT_TESTE)
    monkeypatch.setenv("REV_JEV_MODEL", MODELO_TESTE)


def _resposta_noul(valores: dict[str, float]) -> dict[str, Any]:
    return {
        "model": "jev-1.13-free",
        "answers": {
            id_pergunta: {"type": "noul", "noul": valor}
            for id_pergunta, valor in valores.items()
        },
        "usage": {"input_tokens": 294, "cost": 0},
    }


def _arquivo_texto(tmp_path: Path, nome: str, conteudo: str) -> Path:
    caminho = tmp_path / nome
    caminho.write_text(conteudo, encoding="utf-8")
    return caminho


def _rubrica_tmp(tmp_path: Path, rubrica: Any = RUBRICA_MINIMA) -> Path:
    return _arquivo_texto(tmp_path, "rubrica.json", json.dumps(rubrica))


def _argv(
    tmp_path: Path,
    *,
    rubrica: Path | None = None,
    ultima_fala: Path | None = None,
    objetivo: str | None = None,
) -> list[str]:
    rascunho = _arquivo_texto(tmp_path, "rascunho.txt", "texto do rascunho")
    argv = [
        "--rascunho",
        str(rascunho),
        "--rubrica",
        str(rubrica or _rubrica_tmp(tmp_path)),
    ]
    if ultima_fala is not None:
        argv += ["--ultima-fala", str(ultima_fala)]
    if objetivo is not None:
        argv += ["--objetivo", objetivo]
    return argv


# ---------------------------------------------------------------- unit


@pytest.mark.unit
def test_payload_monta_state_e_questions_da_rubrica(
    tmp_path: Path, controle_http: _ControleHttp, credencial_jev: None
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )
    ultima = _arquivo_texto(tmp_path, "ultima.txt", "fala anterior do humano")

    codigo = jev.main(
        _argv(tmp_path, ultima_fala=ultima, objetivo="decidir entre A e B")
    )

    assert codigo == 0
    payload = controle_http.chamadas[0]["payload"]
    assert payload["state"] == {
        "draft": "texto do rascunho",
        "last_user_message": "fala anterior do humano",
        "goal": "decidir entre A e B",
    }
    assert set(payload["questions"]) == {"criterio_critico", "criterio_aviso"}
    assert payload["questions"]["criterio_critico"] == {
        "type": "noul",
        "instructions": "Is the draft self-contained for the reader?",
    }


@pytest.mark.unit
def test_state_inclui_apenas_o_rascunho_sem_opcionais(
    tmp_path: Path, controle_http: _ControleHttp, credencial_jev: None
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    payload = controle_http.chamadas[0]["payload"]
    assert payload["state"] == {"draft": "texto do rascunho"}


@pytest.mark.unit
def test_linhas_de_saida_seguem_formato_nome_p_corte_estado(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.95, "criterio_aviso": 0.4})
    )

    jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert "criterio_critico 0.95 0.7 APROVADO" in saida
    assert "criterio_aviso 0.40 0.7 REPROVADO" in saida


@pytest.mark.unit
def test_critico_abaixo_do_corte_veta_com_lista_de_criterios(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.4, "criterio_aviso": 0.9})
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 0
    assert saida.rstrip("\n").endswith(
        "VEREDITO: REVISAR (criterios: criterio_critico)"
    )


@pytest.mark.unit
def test_nao_critica_reprovada_nao_veta_e_veredito_fica_aprovado(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.8, "criterio_aviso": 0.4})
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 0
    assert "criterio_aviso 0.40 0.7 REPROVADO" in saida
    assert saida.rstrip("\n").endswith(
        "VEREDITO: APROVADO (avisos: criterio_aviso)"
    )


@pytest.mark.unit
def test_aviso_reprovado_entra_prefixado_na_lista_do_veredito(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.1, "criterio_aviso": 0.2})
    )

    jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert saida.rstrip("\n").endswith(
        "VEREDITO: REVISAR (criterios: criterio_critico, aviso: criterio_aviso)"
    )


@pytest.mark.unit
def test_critico_abaixo_do_piso_reprova(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.4, "criterio_aviso": 0.9})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_FAIXAS)

    codigo = jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert codigo == 0
    assert "criterio_critico 0.40 0.6 REPROVADO" in saida
    assert "criterio_aviso 0.90 0.7 APROVADO" in saida
    assert saida.rstrip("\n").endswith(
        "VEREDITO: REVISAR (criterios: criterio_critico)"
    )


@pytest.mark.unit
def test_critico_entre_piso_e_corte_vira_aviso_e_nao_veta(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.55, "criterio_aviso": 0.9})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_FAIXAS)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert "criterio_critico 0.55 0.6 AVISO" in saida
    assert saida.rstrip("\n").endswith(
        "VEREDITO: APROVADO (avisos: criterio_critico)"
    )


@pytest.mark.unit
def test_critico_no_corte_aprova_sem_aviso(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.6, "criterio_aviso": 0.9})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_FAIXAS)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert "criterio_critico 0.60 0.6 APROVADO" in saida
    assert saida.rstrip("\n").endswith("VEREDITO: APROVADO")


@pytest.mark.unit
def test_critica_sem_piso_nao_tem_faixa_de_aviso(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.65, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert "criterio_critico 0.65 0.7 REPROVADO" in saida
    assert "AVISO" not in saida


@pytest.mark.unit
def test_sintese_no_topo_levanta_o_volume_para_0_7(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"volume_adequado": 0.3, "sintese_presente": 0.8})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_CREDITO)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert "volume_adequado 0.70 0.6 APROVADO" in saida
    assert "sintese_presente 0.80 0.7 APROVADO" in saida
    assert saida.rstrip("\n").endswith("VEREDITO: APROVADO")


@pytest.mark.unit
def test_sintese_fraca_nao_levanta_o_volume(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"volume_adequado": 0.3, "sintese_presente": 0.6})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_CREDITO)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert "volume_adequado 0.30 0.6 REPROVADO" in saida
    assert "sintese_presente 0.60 0.7 REPROVADO" in saida
    assert saida.rstrip("\n").endswith(
        "VEREDITO: REVISAR (criterios: volume_adequado, aviso: sintese_presente)"
    )


@pytest.mark.unit
def test_credito_nao_diminui_volume_alto(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"volume_adequado": 0.9, "sintese_presente": 0.8})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_CREDITO)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert "volume_adequado 0.90 0.6 APROVADO" in saida


@pytest.mark.unit
def test_log_registra_volume_depois_do_credito(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    isolated_home: Path,
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"volume_adequado": 0.3, "sintese_presente": 0.8})
    )
    rubrica = _rubrica_tmp(tmp_path, RUBRICA_CREDITO)

    jev.main(_argv(tmp_path, rubrica=rubrica))

    log = isolated_home / ".local" / "state" / "opencode" / "revisao-jev.jsonl"
    registro = json.loads(log.read_text(encoding="utf-8").splitlines()[0])
    assert registro["perguntas"] == {
        "volume_adequado": 0.7,
        "sintese_presente": 0.8,
    }


@pytest.mark.unit
def test_sem_credencial_imprime_indisponivel_e_sai_2(
    tmp_path: Path, controle_http: _ControleHttp, capsys: pytest.CaptureFixture[str]
) -> None:
    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    for nome in ENV_CREDENCIAIS:
        assert nome in saida
    assert controle_http.chamadas == []


@pytest.mark.unit
def test_envs_parciais_citam_somente_as_envs_faltantes(
    tmp_path: Path,
    controle_http: _ControleHttp,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv("REV_JEV_API_KEY", CHAVE_FICTICIA)

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    assert "REV_JEV_ENDPOINT" in saida
    assert "REV_JEV_MODEL" in saida
    assert "REV_JEV_API_KEY" not in saida
    assert controle_http.chamadas == []


@pytest.mark.unit
def test_erro_http_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.falhar_com(
        urllib.error.HTTPError(ENDPOINT_TESTE, 401, "Unauthorized", {}, None)
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert "REVISAO INDISPONIVEL: HTTP 401" in saida


@pytest.mark.unit
def test_erro_de_rede_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.falhar_com(urllib.error.URLError("timed out"))

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    assert "falha de rede" in saida
    assert "timed out" in saida


@pytest.mark.unit
def test_resposta_truncada_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    credencial_jev: None,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    class _RespostaTruncada:
        def __enter__(self) -> "_RespostaTruncada":
            return self

        def __exit__(self, *exc: object) -> bool:
            return False

        def read(self) -> bytes:
            raise http.client.IncompleteRead(partial=b"{")

    def fake_urlopen(
        requisicao: Any, timeout: float | None = None
    ) -> _RespostaTruncada:
        return _RespostaTruncada()

    monkeypatch.setattr(jev.urllib.request, "urlopen", fake_urlopen)

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    assert "falha HTTP" in saida


@pytest.mark.unit
def test_resposta_sem_answers_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta({"model": "jev-1.13-free"})

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert "REVISAO INDISPONIVEL: resposta invalida" in saida


@pytest.mark.unit
def test_resposta_sem_noul_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        {"answers": {"criterio_critico": {"type": "noul"}, "criterio_aviso": {
            "type": "noul", "noul": 0.9,
        }}}
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert "REVISAO INDISPONIVEL: resposta invalida" in saida


@pytest.mark.unit
def test_rascunho_inexistente_imprime_indisponivel_e_sai_2(
    tmp_path: Path, controle_http: _ControleHttp, capsys: pytest.CaptureFixture[str]
) -> None:
    argv = [
        "--rascunho",
        str(tmp_path / "ausente.txt"),
        "--rubrica",
        str(_rubrica_tmp(tmp_path)),
    ]

    codigo = jev.main(argv)

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    assert controle_http.chamadas == []


@pytest.mark.unit
def test_rubrica_sem_perguntas_imprime_indisponivel_e_sai_2(
    tmp_path: Path, controle_http: _ControleHttp, capsys: pytest.CaptureFixture[str]
) -> None:
    rubrica = _rubrica_tmp(tmp_path, rubrica={"perguntas": []})

    codigo = jev.main(_argv(tmp_path, rubrica=rubrica))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")


@pytest.mark.unit
def test_log_jsonl_registra_data_modelo_endpoint_perguntas_veredito(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
    isolated_home: Path,
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    log = isolated_home / ".local" / "state" / "opencode" / "revisao-jev.jsonl"
    linhas = log.read_text(encoding="utf-8").splitlines()
    assert len(linhas) == 1
    registro = json.loads(linhas[0])
    assert registro["endpoint"] == ENDPOINT_TESTE
    assert registro["perguntas"] == {
        "criterio_critico": 0.9,
        "criterio_aviso": 0.9,
    }
    assert "APROVADO" in registro["veredito"]
    assert registro["modelo"]
    assert registro["data"]


@pytest.mark.unit
def test_envs_genericas_configuram_endpoint_chave_e_modelo(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_jev: None,
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_TESTE
    assert chamada["chave"] == CHAVE_FICTICIA
    assert chamada["payload"]["model"] == MODELO_TESTE


@pytest.mark.unit
def test_segredo_nao_aparece_em_nenhuma_saida(
    tmp_path: Path,
    controle_http: _ControleHttp,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv("REV_JEV_API_KEY", CHAVE_FICTICIA)
    monkeypatch.setenv("REV_JEV_ENDPOINT", ENDPOINT_TESTE)
    monkeypatch.setenv("REV_JEV_MODEL", MODELO_TESTE)
    controle_http.falhar_com(
        urllib.error.HTTPError(ENDPOINT_TESTE, 500, "boom", {}, None)
    )

    jev.main(_argv(tmp_path))

    capturado = capsys.readouterr()
    assert CHAVE_FICTICIA not in capturado.out
    assert CHAVE_FICTICIA not in capturado.err
    assert "Authorization" not in capturado.out
    assert "Authorization" not in capturado.err


@pytest.mark.unit
def test_chamada_http_real_usa_timeout_nomeado_e_bearer(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    capturadas: dict[str, Any] = {}

    class _RespostaFake:
        def __enter__(self) -> "_RespostaFake":
            return self

        def __exit__(self, *exc: object) -> bool:
            return False

        def read(self) -> bytes:
            return b"{}"

    def fake_urlopen(requisicao: Any, timeout: float | None = None) -> _RespostaFake:
        capturadas["url"] = requisicao.full_url
        capturadas["auth"] = requisicao.get_header("Authorization")
        capturadas["timeout"] = timeout
        return _RespostaFake()

    monkeypatch.setattr(jev.urllib.request, "urlopen", fake_urlopen)

    jev.postar_payload(ENDPOINT_TESTE, "chave-qualquer", {"a": 1})

    assert capturadas["url"] == ENDPOINT_TESTE
    assert capturadas["auth"] == "Bearer chave-qualquer"
    assert capturadas["timeout"] == jev.JEV_TIMEOUT_S == 15


@pytest.mark.unit
def test_rubrica_real_tem_cinco_perguntas_completas() -> None:
    dados = json.loads(CAMINHO_RUBRICA.read_text(encoding="utf-8"))
    perguntas = dados["perguntas"]

    ids = [pergunta["id"] for pergunta in perguntas]
    assert len(perguntas) == 5
    assert len(set(ids)) == 5
    assert "confianca_explicita" not in ids
    assert "estado_reapresentado" not in ids
    assert "sem_identificador_interno" not in ids
    for pergunta in perguntas:
        assert isinstance(pergunta["id"], str) and pergunta["id"]
        assert isinstance(pergunta["instructions"], str)
        assert pergunta["instructions"].strip()
        assert isinstance(pergunta["corte"], float)
        assert 0.0 < pergunta["corte"] < 1.0
        assert isinstance(pergunta["critica"], bool)
        assert pergunta["criteria"]["true"].strip()
        assert pergunta["criteria"]["false"].strip()

    criticas = {pergunta["id"] for pergunta in perguntas if pergunta["critica"]}
    assert criticas == {
        "volume_adequado",
        "sem_pressuposicao",
        "arquivo_interno_declarado",
        "uma_decisao_por_mensagem",
    }
    for pergunta in perguntas:
        if pergunta["critica"]:
            assert pergunta["piso"] == 0.5
            assert pergunta["corte"] == 0.6

    por_id = {pergunta["id"]: pergunta for pergunta in perguntas}
    volume = por_id["volume_adequado"]["instructions"]
    assert volume.count("\n\n") == 1
    assert "Up to about 1 short paragraph" in volume
    assert "decreases the score sharply" in volume
    assert "next to 0.7" in volume
    assert por_id["sintese_presente"]["instructions"] == (
        "If the draft is long, does it start with a one-line summary of "
        "what it proposes or decides?"
    )
    assert por_id["uma_decisao_por_mensagem"]["instructions"] == (
        "Does the draft ask the reader for at most one decision? A status "
        "update, an answer or a deliverable that asks for no decision also "
        "counts as yes."
    )
    assert por_id["arquivo_interno_declarado"]["instructions"] == (
        "Does the draft handle internal files well? It does when it names no "
        "internal file, or when it first says in a short phrase what each "
        "file it names is or contains. An internal file is a document, "
        "script or config file. Function names and other code symbols do not "
        "count as files."
    )


# ---------------------------------------------------------- integration


@pytest.mark.integration
def test_chamada_real_com_envs_genericas_configuradas(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    envs_ausentes = [nome for nome in ENV_CREDENCIAIS if not os.environ.get(nome)]
    if envs_ausentes:
        pytest.fail(
            "Env(s) ausente(s): "
            + ", ".join(envs_ausentes)
            + ". Exporte REV_JEV_API_KEY='<chave>', "
            "REV_JEV_ENDPOINT='<endpoint>' e REV_JEV_MODEL='<modelo>' antes "
            "de executar a chamada real de integração."
        )

    rascunho = _arquivo_texto(
        tmp_path,
        "rascunho.txt",
        "Escolha entre a opcao A e a opcao B ate sexta-feira, por favor.",
    )

    codigo = jev.main(
        ["--rascunho", str(rascunho), "--rubrica", str(CAMINHO_RUBRICA)]
    )

    saida = capsys.readouterr().out
    assert codigo == 0
    linhas = saida.splitlines()
    linhas_de_pergunta = [
        linha for linha in linhas if not linha.startswith("VEREDITO:")
    ]
    assert len(linhas_de_pergunta) == 5
    assert linhas[-1].startswith("VEREDITO:")
