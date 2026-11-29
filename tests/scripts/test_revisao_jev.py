"""Testes do script de revisao de pre-envio via Jev (scripts/revisao-jev.py).

Todos os testes unitarios mockam o cliente HTTP do script (`postar_payload`):
nenhuma chamada de rede acontece fora do teste de integracao. A fixture
autouse `isolated_home` (tests/conftest.py) redireciona HOME, de modo que
auth.json e o log JSONL caem em diretorio temporario.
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

ENDPOINT_CONSOLE = "https://opencode.ai/inference/systemone/v1/systemone"
ENDPOINT_GO = "https://opencode.ai/inference/go/systemone/v1/systemone"
ENDPOINT_TYPESAFE = "https://api.typesafe.ai/v1/systemone"

CHAVE_FICTICIA = "chave-de-teste-nao-real-123"

ENV_CREDENCIAIS = [
    "OPENCODE_API_KEY",
    "OPENCODE_GO_API_KEY",
    "TYPESAFE_API_KEY",
    "REV_JEV_MODEL",
]
ENV_CAMINHOS = ["XDG_DATA_HOME", "XDG_STATE_HOME"]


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

    def postar(self, endpoint: str, chave: str, payload: dict[str, Any]) -> dict[str, Any]:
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
def credencial_console(monkeypatch: pytest.MonkeyPatch) -> None:
    """Dá credencial console via env para testes de fluxo que chegam ao HTTP."""

    monkeypatch.setenv("OPENCODE_API_KEY", CHAVE_FICTICIA)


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


def _escrever_auth_json(home: Path, entradas: dict[str, Any]) -> Path:
    caminho = home / ".local" / "share" / "opencode" / "auth.json"
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(json.dumps(entradas), encoding="utf-8")
    return caminho


# ---------------------------------------------------------------- unit


@pytest.mark.unit
def test_payload_monta_state_e_questions_da_rubrica(
    tmp_path: Path, controle_http: _ControleHttp, credencial_console: None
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
    tmp_path: Path, controle_http: _ControleHttp, credencial_console: None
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
    credencial_console: None,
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
    credencial_console: None,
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
    credencial_console: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.8, "criterio_aviso": 0.4})
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 0
    assert "criterio_aviso 0.40 0.7 REPROVADO" in saida
    assert saida.rstrip("\n").endswith("VEREDITO: APROVADO")


@pytest.mark.unit
def test_aviso_reprovado_entra_prefixado_na_lista_do_veredito(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_console: None,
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
def test_sem_credencial_imprime_indisponivel_e_sai_2(
    tmp_path: Path, controle_http: _ControleHttp, capsys: pytest.CaptureFixture[str]
) -> None:
    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert saida.startswith("REVISAO INDISPONIVEL: ")
    assert controle_http.chamadas == []


@pytest.mark.unit
def test_erro_http_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_console: None,
    capsys: pytest.CaptureFixture[str],
) -> None:
    controle_http.falhar_com(
        urllib.error.HTTPError(ENDPOINT_CONSOLE, 401, "Unauthorized", {}, None)
    )

    codigo = jev.main(_argv(tmp_path))

    saida = capsys.readouterr().out
    assert codigo == 2
    assert "REVISAO INDISPONIVEL: HTTP 401" in saida


@pytest.mark.unit
def test_erro_de_rede_imprime_indisponivel_e_sai_2(
    tmp_path: Path,
    controle_http: _ControleHttp,
    credencial_console: None,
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
    credencial_console: None,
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
    credencial_console: None,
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
    credencial_console: None,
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
    credencial_console: None,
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
    assert registro["endpoint"] == ENDPOINT_CONSOLE
    assert registro["perguntas"] == {
        "criterio_critico": 0.9,
        "criterio_aviso": 0.9,
    }
    assert "APROVADO" in registro["veredito"]
    assert registro["modelo"]
    assert registro["data"]


@pytest.mark.unit
def test_rota_console_via_env_usa_modelo_free(
    tmp_path: Path, controle_http: _ControleHttp, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENCODE_API_KEY", CHAVE_FICTICIA)
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_CONSOLE
    assert chamada["chave"] == CHAVE_FICTICIA
    assert chamada["payload"]["model"] == "jev-1.13-free"


@pytest.mark.unit
def test_rota_console_via_auth_json(tmp_path: Path, controle_http: _ControleHttp, isolated_home: Path) -> None:
    _escrever_auth_json(
        isolated_home,
        {"opencode": {"type": "api", "key": CHAVE_FICTICIA}},
    )
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_CONSOLE
    assert chamada["chave"] == CHAVE_FICTICIA
    assert chamada["payload"]["model"] == "jev-1.13-free"


@pytest.mark.unit
def test_rota_go_via_env_usa_modelo_jev_1_14(
    tmp_path: Path, controle_http: _ControleHttp, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENCODE_GO_API_KEY", CHAVE_FICTICIA)
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_GO
    assert chamada["payload"]["model"] == "jev-1.14"


@pytest.mark.unit
def test_rota_go_via_auth_json(tmp_path: Path, controle_http: _ControleHttp, isolated_home: Path) -> None:
    _escrever_auth_json(
        isolated_home,
        {"opencode-go": {"type": "api", "key": CHAVE_FICTICIA}},
    )
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_GO
    assert chamada["chave"] == CHAVE_FICTICIA


@pytest.mark.unit
def test_rota_typesafe_via_env(
    tmp_path: Path, controle_http: _ControleHttp, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("TYPESAFE_API_KEY", CHAVE_FICTICIA)
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    chamada = controle_http.chamadas[0]
    assert chamada["endpoint"] == ENDPOINT_TYPESAFE
    assert chamada["chave"] == CHAVE_FICTICIA
    assert chamada["payload"]["model"] == "jev-1.14"


@pytest.mark.unit
def test_console_tem_prioridade_sobre_go(
    tmp_path: Path, controle_http: _ControleHttp, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENCODE_API_KEY", CHAVE_FICTICIA)
    monkeypatch.setenv("OPENCODE_GO_API_KEY", "outra-chave")
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    assert controle_http.chamadas[0]["endpoint"] == ENDPOINT_CONSOLE


@pytest.mark.unit
def test_override_rev_jev_model_prevalece_sobre_o_padrao_da_rota(
    tmp_path: Path, controle_http: _ControleHttp, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("OPENCODE_API_KEY", CHAVE_FICTICIA)
    monkeypatch.setenv("REV_JEV_MODEL", "jev-9.99-teste")
    controle_http.definir_resposta(
        _resposta_noul({"criterio_critico": 0.9, "criterio_aviso": 0.9})
    )

    jev.main(_argv(tmp_path))

    assert controle_http.chamadas[0]["payload"]["model"] == "jev-9.99-teste"


@pytest.mark.unit
def test_segredo_nao_aparece_em_nenhuma_saida(
    tmp_path: Path, controle_http: _ControleHttp, isolated_home: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _escrever_auth_json(
        isolated_home,
        {"opencode": {"type": "api", "key": CHAVE_FICTICIA}},
    )
    controle_http.falhar_com(urllib.error.HTTPError(ENDPOINT_CONSOLE, 500, "boom", {}, None))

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

    jev.postar_payload(ENDPOINT_CONSOLE, "chave-qualquer", {"a": 1})

    assert capturadas["url"] == ENDPOINT_CONSOLE
    assert capturadas["auth"] == "Bearer chave-qualquer"
    assert capturadas["timeout"] == jev.JEV_TIMEOUT_S == 15


@pytest.mark.unit
def test_rubrica_real_tem_oito_perguntas_completas() -> None:
    dados = json.loads(CAMINHO_RUBRICA.read_text(encoding="utf-8"))
    perguntas = dados["perguntas"]

    assert len(perguntas) == 8
    ids = [pergunta["id"] for pergunta in perguntas]
    assert len(set(ids)) == 8
    for pergunta in perguntas:
        assert isinstance(pergunta["id"], str) and pergunta["id"]
        assert isinstance(pergunta["instructions"], str) and pergunta["instructions"].strip()
        assert isinstance(pergunta["corte"], float)
        assert 0.0 < pergunta["corte"] < 1.0
        assert isinstance(pergunta["critica"], bool)
        assert pergunta["criteria"]["true"].strip()
        assert pergunta["criteria"]["false"].strip()

    criticas = {pergunta["id"] for pergunta in perguntas if pergunta["critica"]}
    assert criticas == {
        "volume_adequado",
        "sem_pressuposicao",
        "sem_identificador_interno",
        "arquivo_interno_declarado",
        "uma_decisao_por_mensagem",
    }


# ---------------------------------------------------------- integration


@pytest.mark.integration
def test_chamada_real_console_com_jev_1_13_free(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    chave = os.environ.get("OPENCODE_API_KEY")
    if not chave:
        pytest.fail(
            "OPENCODE_API_KEY ausente no ambiente: exporte a chave do Console do "
            "OpenCode (ex.: export OPENCODE_API_KEY=...) para executar a chamada "
            "real deste teste de integracao"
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
    assert len(linhas_de_pergunta) == 8
    assert linhas[-1].startswith("VEREDITO:")
