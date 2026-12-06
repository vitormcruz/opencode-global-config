"""Textos do revisor de comunicação: regras globais, skill e subagente."""

from pathlib import Path

import pytest


def _caminhos(repo_root: Path) -> tuple[Path, Path, Path]:
    harness = repo_root / "harness-conf"
    return (
        harness / "AGENTS.base.md",
        harness / "skills" / "question-orchestration" / "SKILL.md",
        harness / "agents" / "revisor-comunicacao.md",
    )


def _secao(caminho: Path, titulo: str) -> str:
    """Corpo da seção, do título até o próximo título, sem bordas."""
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    inicio = linhas.index(titulo)
    fim = len(linhas)
    for indice in range(inicio + 1, len(linhas)):
        if linhas[indice].startswith("#"):
            fim = indice
            break
    return "\n".join(linhas[inicio + 1 : fim]).strip()


def _texto_corrido(texto: str) -> str:
    return " ".join(texto.split())


@pytest.mark.unit
def test_protocolo_do_revisor_e_igual_na_base_e_na_skill(repo_root: Path) -> None:
    base, skill, _ = _caminhos(repo_root)

    da_base = _secao(base, "### Revisor de Comunicação")
    da_skill = _secao(skill, "## Revisor de Comunicação")

    assert da_base
    assert da_base == da_skill


@pytest.mark.unit
def test_protocolo_do_revisor_permite_ate_tres_chamadas(repo_root: Path) -> None:
    base, _, _ = _caminhos(repo_root)
    protocolo = _texto_corrido(_secao(base, "### Revisor de Comunicação"))

    assert "até a terceira chamada" in protocolo
    assert "corrija uma última vez e envie" in protocolo
    assert "a mensagem enviada não menciona a revisão" in protocolo
    assert "Avisos entre parênteses não bloqueiam o envio" in protocolo


@pytest.mark.unit
def test_base_tem_sintese_no_inicio_e_retomada_do_contexto_distante(
    repo_root: Path,
) -> None:
    base, _, _ = _caminhos(repo_root)
    texto = _texto_corrido(base.read_text(encoding="utf-8"))

    assert "Resposta que precisou ser longa abre com uma linha de síntese" in texto
    assert "termina com uma linha de síntese" not in texto
    assert "Retomada só do que ficou para trás" in texto
    assert "não aparecer há mais de dez mensagens" in texto
    assert "Memória decai" not in texto
    assert "força da confiança" not in texto
    assert (
        "Nunca use número, código, sigla ou identificador interno do plano"
        in texto
    )


@pytest.mark.unit
def test_skill_traz_o_ponto_e_so_retoma_o_que_ficou_para_tras(
    repo_root: Path,
) -> None:
    _, skill, _ = _caminhos(repo_root)
    titulo = "## Contextualização com artefato persistido"
    secao = _texto_corrido(_secao(skill, titulo))

    assert "traz o ponto de que ela depende" in secao
    assert "o que é pedido e o que muda com a resposta" in secao
    assert "pausa longa" in secao
    assert "compactação de contexto" in secao
    assert "não aparecer há mais de dez mensagens" in secao
    assert "a fase atual" not in secao


@pytest.mark.unit
def test_subagente_revisor_segue_as_regras_novas(repo_root: Path) -> None:
    _, _, subagente = _caminhos(repo_root)
    texto = _texto_corrido(subagente.read_text(encoding="utf-8"))

    assert "Síntese no início" in texto
    assert "Síntese ao fim" not in texto
    assert "Confiança calibrada" not in texto
    assert "força real da confiança" not in texto
    assert "Contexto decai" not in texto
    assert "Retomada só do que ficou para trás" in texto
    assert "Sem identificador interno" in texto
    assert "600 caracteres" not in texto
    assert "dois parágrafos curtos" in texto
