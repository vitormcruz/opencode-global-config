import re
import unicodedata
from datetime import date
from pathlib import Path

import pytest

# Vigência do guard: aprovada em 2026-12-16. Registros com data no nome
# posterior ou igual ao corte são validados; os anteriores ficam preservados.
DATA_DE_CORTE = date(2026, 12, 16)
TETO_LINHAS = 50
SECOES_FIXAS = ("Resumo", "Pessoas")
PADROES_DE_MODELO = (
    "glm",
    "qwen",
    "claude",
    "gpt",
    "gemini",
    "llama",
    "sonnet",
    "opus",
    "haiku",
    "deepseek",
    "mistral",
)


def _read_spec(repo_root: Path) -> str:
    return (repo_root / "docs" / "README.md").read_text(encoding="utf-8")


@pytest.mark.unit
def test_spec_table_declares_change_record_element(repo_root: Path) -> None:
    content = _read_spec(repo_root)
    table = content.split("### Elementos de Especificação", 1)[1].split(
        "#### Regras de Documentação", 1
    )[0]

    assert (
        "| Registro de Alterações | Markdown de até 50 linhas por ciclo + índice "
        "| curador-produto | docs/changes/ |" in table
    )


@pytest.mark.unit
def test_documentation_rules_declare_change_record_section(
    repo_root: Path,
) -> None:
    content = _read_spec(repo_root)
    section = content.split("###### Registro de Alterações", 1)[1]

    for phrase in (
        "registro histórico do ciclo",
        "pelo menos uma pessoa",
        "`docs/changes/`",
        "não é editado",
        "finalização autorizada",
        "atualiza ou cria o índice",
        "Pessoa é ser humano",
        "agentes e modelos não são pessoas do registro",
        "Até 50 linhas",
        "`## Resumo`",
        "`## Pessoas`",
        "hashes de commit",
        "evidências de teste",
        "histórico de tarefas",
    ):
        assert phrase in section


@pytest.mark.unit
def test_specification_index_points_to_change_records(repo_root: Path) -> None:
    content = _read_spec(repo_root)
    index = content.split("## Índice dos Documentos de Especificação", 1)[
        1
    ].split("### Definição de Escopo", 1)[0]

    assert "[Registro de Alterações](changes/README.md)" in index
    assert "`docs/changes/`" in index
    # Regras de Produto não tem documento persistente e não integra o índice
    # (decisão humana de 2026-10-26).
    assert "Regras de Produto" not in index


@pytest.mark.unit
def test_change_record_index_file_exists(repo_root: Path) -> None:
    assert (repo_root / "docs" / "changes" / "README.md").is_file()


def _registro_limpo() -> str:
    return (
        "# Mudança conceitual de exemplo\n"
        "\n"
        "Encerrado em 2026-12-30.\n"
        "\n"
        "## Resumo\n"
        "\n"
        "O produto passou a registrar apenas o conceito da mudança.\n"
        "A regra vive na Especificação do Produto do projeto.\n"
        "\n"
        "## Pessoas\n"
        "\n"
        "- humano: decisões do ciclo.\n"
    )


def _registro_estourado(linhas: int, newline_final: bool = True) -> str:
    corpo = [
        "# Registro longo de exemplo",
        "",
        "Encerrado em 2026-12-30.",
        "",
        "## Resumo",
        "",
        *["Conteúdo conceitual do ciclo."] * (linhas - 10),
        "",
        "## Pessoas",
        "",
        "- humano: decisões do ciclo.",
    ]
    texto = "\n".join(corpo)
    sufixo = "\n" if newline_final else ""
    return texto + sufixo


def _escrever_registro(tmp_path: Path, texto: str) -> str:
    caminho = tmp_path / "2026-12-30-exemplo.md"
    caminho.write_text(texto, encoding="utf-8")
    return caminho.read_text(encoding="utf-8")


def _sem_acento(texto: str) -> str:
    return "".join(
        caractere
        for caractere in unicodedata.normalize("NFD", texto)
        if not unicodedata.combining(caractere)
    )


def _conta_linhas_fisicas(texto: str) -> int:
    # Conta também a última linha sem newline final: count("\n") sozinho
    # subconta arquivos sem newline no fim.
    return texto.count("\n") + (0 if texto.endswith("\n") else 1)


def _violacoes_registro(texto: str) -> list[str]:
    """Devolve uma mensagem por regra violada pelo texto do registro.

    Cada mensagem aponta a linha e o trecho, para revisão humana rápida
    em caso de falso positivo.
    """
    violacoes: list[str] = []
    numero_de_linhas = _conta_linhas_fisicas(texto)
    if numero_de_linhas > TETO_LINHAS:
        violacoes.append(
            f"excede o teto de {TETO_LINHAS} linhas: tem {numero_de_linhas}"
        )

    linhas = texto.splitlines()
    secoes_presentes = {
        match.group(1)
        for linha in linhas
        if (match := re.match(r"^##\s+(.*?)\s*$", linha))
    }
    faltantes = [secao for secao in SECOES_FIXAS if secao not in secoes_presentes]
    if faltantes:
        violacoes.append(f"falta seção fixa: {', '.join(faltantes)}")

    for indice, linha in enumerate(linhas, start=1):
        match = re.match(r"^##\s+(.*?)\s*$", linha)
        if match and match.group(1) not in SECOES_FIXAS:
            violacoes.append(
                f"linha {indice}: seção fora do padrão: {linha!r}"
            )
        if linha.lstrip().startswith("#") and "evidencia" in _sem_acento(
            linha.lower()
        ):
            violacoes.append(
                f"linha {indice}: cabeçalho de evidência: {linha!r}"
            )
        for padrao in PADROES_DE_MODELO:
            if re.search(rf"\b{padrao}\b", linha, re.IGNORECASE):
                violacoes.append(
                    f"linha {indice}: menção a modelo: {linha!r}"
                )
        for match in re.finditer(r"\b[0-9a-fA-F]{7,64}\b", linha):
            # Hash real tem ao menos um dígito e ao menos uma letra de
            # "a" a "f": número inteiro longo (ex.: 2000000) não tem
            # letra; palavra de 7 letras só com a, b, c, d, e, f (ex.:
            # "acabada") não tem dígito.
            token = match.group()
            if re.search(r"[0-9]", token) and re.search(
                r"[a-f]", token, re.IGNORECASE
            ):
                violacoes.append(
                    f"linha {indice}: possível hash: {token!r}"
                )
    return violacoes


@pytest.mark.unit
def test_registro_com_51_linhas_falha(tmp_path: Path) -> None:
    texto = _escrever_registro(tmp_path, _registro_estourado(51))
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_registro_com_50_linhas_passa(tmp_path: Path) -> None:
    texto = _escrever_registro(tmp_path, _registro_estourado(50))
    assert _violacoes_registro(texto) == []


@pytest.mark.unit
def test_registro_sem_resumo_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "## Resumo\n\nO produto passou a registrar apenas o conceito "
        "da mudança.\nA regra vive na Especificação do Produto do projeto.\n\n",
        "",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_registro_sem_pessoas_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "\n## Pessoas\n\n- humano: decisões do ciclo.\n", "\n"
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_secao_de_evidencia_falha(tmp_path: Path) -> None:
    texto = _registro_limpo() + "## Evidências\n\n- 112 testes verdes.\n"
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_secao_de_detalhes_falha(tmp_path: Path) -> None:
    texto = _registro_limpo() + "## Detalhes\n\n- tarefa um concluída.\n"
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_hash_hexadecimal_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "A regra vive na Especificação do Produto do projeto.",
        "A regra vive na Especificação do Produto do projeto (a3f9c2e).",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_mencao_a_modelo_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "- humano: decisões do ciclo.",
        "- humano: decisões do ciclo.\n- revisão feita pelo modelo glm.",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_registro_limpo_passa(tmp_path: Path) -> None:
    texto = _escrever_registro(tmp_path, _registro_limpo())
    assert _violacoes_registro(texto) == []


@pytest.mark.unit
def test_numero_longo_sem_letra_nao_e_hash(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "A regra vive na Especificação do Produto do projeto.",
        "O catálogo passou de 2000000 itens.",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto) == []


@pytest.mark.unit
def test_palavra_sem_digito_nao_e_hash(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "A regra vive na Especificação do Produto do projeto.",
        "A conferência do conceito ficou acabada no ciclo.",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto) == []


@pytest.mark.unit
def test_hash_em_maiusculas_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "A regra vive na Especificação do Produto do projeto.",
        "A regra vive na Especificação do Produto do projeto (A3F9C2E).",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_hash_de_40_caracteres_falha(tmp_path: Path) -> None:
    texto = _registro_limpo().replace(
        "A regra vive na Especificação do Produto do projeto.",
        "A regra vive na Especificação do Produto do projeto "
        "(9d1c0a7f3b8e6d2c5a4f0b9e8d7c6a5f4b3a2d1e).",
    )
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_evidencia_sem_acento_falha(tmp_path: Path) -> None:
    texto = _registro_limpo() + "## Evidencias\n\n- suíte completa verde.\n"
    texto = _escrever_registro(tmp_path, texto)
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_51_linhas_sem_newline_final_falha(tmp_path: Path) -> None:
    texto = _escrever_registro(tmp_path, _registro_estourado(51, False))
    assert _violacoes_registro(texto)


@pytest.mark.unit
def test_registros_vigentes_passam_no_guard(repo_root: Path) -> None:
    diretorio = repo_root / "docs" / "changes"
    vigentes = []
    for caminho in sorted(diretorio.glob("*.md")):
        try:
            data = date.fromisoformat(caminho.name[:10])
        except ValueError:
            # Nome sem data (ex.: o índice da pasta) fica fora da vigência.
            continue
        if data >= DATA_DE_CORTE:
            vigentes.append(caminho)
    assert vigentes, "nenhum registro vigente encontrado"
    for caminho in vigentes:
        texto = caminho.read_text(encoding="utf-8")
        assert _violacoes_registro(texto) == [], caminho.name
