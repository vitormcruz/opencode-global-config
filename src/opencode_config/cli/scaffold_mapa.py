"""Geração dos scaffolds de documentação e testes-produto do mapa."""

from __future__ import annotations

import sys
from collections.abc import Sequence
from pathlib import Path
from textwrap import dedent
from typing import TextIO

DOC_TEMPLATE = dedent(
    """
    ## Índice dos Documentos de Especificação

    | Elemento | Documento |
    |----------|-----------|
    | Regras de Negócio | `docs/specs/regras-negocio.md` |
    | Critérios de Aceite + Requisitos | `docs/specs/` |
    | Modelo de Dados | `docs/modelo.dbml` |
    | Threat Model | `docs/threat-model.md` |
    | Testes de Validação de Produto | `docs/specs/testes/testes-validacao-produto.md` |
    | Plano de Testes | não armazenado |
    | Identidade Visual | `plan/ui/` |
    | ADR (Arquitetura) | `docs/adr/` |
    | Registro de Alterações | `docs/changes/` |

    ## Especificação do Produto

    Esta seção especifica como o escopo deve ser definido/elicitado, o que é usado como documentação de
    especificação, quais testes os agentes devem realizar, seus formatos e onde essa documentação repousa
    no repositório.

    ### Definição de Escopo

    O analista deve elicitar:
    - Requisitos funcionais e não funcionais
    - Critérios de aceitação por exemplos
    - Organizados por histórias de usuário
    - Critérios devem referenciar requisitos funcionais
    - Nenhum requisito pode ficar sem critério
    Skill recomendada: (opcional — humano define)

    ### Elementos de Especificação

    | Elemento | Formato/Ferramenta | Agente Responsável | Destino |
    |----------|-------------------|-------------------|---------|
    | Critérios de Aceite + Requisitos | Concordion | eng-software | docs/specs/ |
    | Regras de Produto | Tabela | eng-software | armazenado no planejamento e descartado depois |
    | Modelo de Dados | DBML | dba | docs/modelo.dbml |
    | Threat Model | Markdown | sec | docs/threat-model.md |
    | Plano de Testes | Markdown | qa | nenhum |
    | Identidade Visual | Protótipo HTML/SVG | front | plan/ui/ |
    | ADR (Arquitetura) | Markdown | eng-software | docs/adr/ |
    | Testes de Validação de Produto | Markdown | curador-produto | docs/specs/testes/testes-validacao-produto.md |
    | Registro de Alterações | Markdown curto por ciclo + índice | curador-produto | docs/changes/ |

    ### Regras de Documentação

    #### Regras Gerais

    - Documentação complementa o código, não o repete
    - Doc derivável do código não se armazena — gere sob demanda
    - Doc desatualizada é pior que ausência de doc
    - Preferir formatos versionáveis (Markdown, Mermaid, DBML)
    - Seguir convenção de nomenclatura do projeto

    #### Critérios de Aceite + Requisitos

    Os critérios de aceite devem estar organizados por
    Funcionalidade levando-se em conta a coesão. Cada
    funcionalidade deve ter um arquivo Concordion
    separado. Os requisitos associados aos critérios
    de aceitação devem estar no mesmo arquivo, e os
    critérios devem referenciar os requisitos que
    estão sendo atendidos.

    #### Regras de Produto

    Manter como tabela no arquivo de planejamento.
    Inicializar com `(a definir)` campos não
    identificados. Cada agente que encontrar campo
    ausente pergunta ao humano e registra antes de
    prosseguir. Formato: Campo | Tam. máx |
    Tipo/Formato | Máscara | Limite | Observação.

    #### Modelo de Dados

    Versionar junto com o código em `docs/modelo.dbml`.
    Regenerar schema diff a cada alteração de modelo.
    Divergências entre modelo e schema são bloqueantes.

    #### Threat Model

    Atualizar a cada ciclo de desenvolvimento.
    Documentar ativos, ameaças, vulnerabilidades e
    controles. Findings high/critical são bloqueantes.

    #### Plano de Testes

    Registrar no arquivo de planejamento: tipos de
    teste (unidade, integração, aceitação), escopo,
    baseline de cobertura. Relatório final deve
    incluir total executados, passaram, falharam,
    skipped e delta de cobertura.

    #### Identidade Visual

    Protótipos em `plan/ui/` aprovados pelo humano
    viram contrato visual. Desvios não autorizados da
    identidade visual aprovada são bloqueantes. Toda
    alteração de identidade requer re-aprovação
    explícita do humano.

    #### ADR (Arquitetura)

    Seguir template ADR: Título, Status, Contexto,
    Decisão, Consequências. Versionar em `docs/adr/`.
    Cada decisão arquitetural significativa gera um
    ADR. ADRs existentes não são alterados — gerar
    novo ADR que referencia o anterior.

    #### Testes de Validação de Produto

    Os testes de validação de produto validam o produto inteiro: são a
    verificação de qualidade completa executada na finalização do ciclo
    de desenvolvimento e em processos de CI/CD, sobre o conjunto
    acumulado de alterações — não ferramenta de trabalho individual por
    agente. É a especificação própria das suítes de validação do
    produto: define
    as suítes, os critérios de execução, as ferramentas, os limites e o
    formato de saída do agregador `testes-produto`. É uma especificação
    documental, não executável: não usa Concordion e não pertence às
    suítes `testes-produto`. Este README e o `AGENTS.md` apenas
    referenciam o arquivo e não reproduzem seus critérios, ferramentas
    ou scripts. O `curador-produto` mantém esta especificação; a
    evolução das suítes acontece por entrevista aprovada pelo humano.

    #### Registro de Alterações

    Se estiver previsto na Especificação do Produto, manter
    um registro histórico por ciclo e uma entrada no índice
    do destino escolhido pelo projeto. `docs/changes/` é
    recomendação, não caminho obrigatório. Registrar a
    alteração, as especificações relacionadas e todas as
    pessoas participantes conhecidas no ciclo, com os papéis
    que exerceram. Todo registro identifica pelo menos uma
    pessoa. O texto é conciso e não reproduz o conteúdo
    operacional do ciclo. Depois de escrito, o registro não
    é editado.

    ### Estratégias de Indexação de Código

    - (preencher com ferramentas selecionadas)

    ## Testes de Validação de Produto

    A especificação das suítes fica no arquivo independente
    `docs/specs/testes/testes-validacao-produto.md`.
    Consulte [Testes de Validação de Produto](specs/testes/testes-validacao-produto.md)
    para definir testes da aplicação, testes dos scripts de teste,
    interface JSON, critérios, orçamento e proibições.
    """
)

DIRETRIZES_REGRAS_TEMPLATE = dedent(
    """
    ## Diretrizes e Regras de Produto

    Consulte a [Especificação do Produto](docs/README.md), parte das
    Diretrizes e Regras de Produto, antes de planejar ou implementar mudanças
    neste repo.
    """
)

TESTES_PRODUTO_TEMPLATE = dedent(
    """
    ### Testes de Validação de Produto

    A especificação das suítes fica no arquivo independente
    `docs/specs/testes/testes-validacao-produto.md`. Esta subseção apenas referencia
    o arquivo e não reproduz suas suítes, seus critérios ou seus scripts.

    Spec: [docs/specs/testes/testes-validacao-produto.md](docs/specs/testes/testes-validacao-produto.md)
    """
)

TESTES_ESPECIALIDADE_TEMPLATE = dedent(
    """
    # Testes de Validação de Produto

    Este documento define as suítes de validação do produto, o contrato
    de saída, os critérios, os limites, as ferramentas e o agregador.

    ## Contrato das Suítes

    Scripts por especialidade e o agregador `testes-produto`.
    Interface JSON: `{ status, findings[] }`. Exit 0 = pass,
    exit 1 = fail. Sem argumentos.

    O agregador chama as suítes definidas neste documento e consolida
    o relatório. Falha se qualquer suíte falhar.

    **PROIBIDO:** bypassar, comentar, remover ou condicionar qualquer
    verificação. Ferramenta ausente não justifica remoção. Reporte o
    finding com instrução de instalação.

    ## Dois níveis de teste

    1. **Testes da aplicação:** validam o conjunto acumulado de alterações
       do ciclo. Testes locais durante a Construção podem orientar o
       trabalho, mas não substituem a execução final; a execução final
       completa e demorada também não substitui os testes locais simples
       e não deve ser repetida a cada correção pequena. As suítes e o
       agregador `testes-produto` executam só depois de todas as
       construções e revisões. Se encontrarem problemas, o fluxo retorna
       à Construção, passa pela Revisão e só então executa os testes
       finais novamente. Depois de duas execuções finais com falha, antes
       da terceira execução, a situação é apresentada ao humano, que
       decide entre realizar uma nova rodada ou fazer outra intervenção.
       A regra vale para qualquer falha, e a intervenção não permite
       avançar sem a aprovação dos testes.
    2. **Testes dos scripts de teste:** validam os scripts das suítes e
       o agregador quando esses scripts mudam.

    ## Especialidades

    As especialidades abaixo são a configuração padrão do scaffold. O
    humano pode renomear, adicionar ou remover especialidades por
    projeto; cada especialidade define seu script de suíte, suas
    ferramentas e seus critérios. O agregador chama as suítes aqui
    definidas.

    ### backend

    **Arquivo:** `testes-produto/backend`

    **Ferramentas:** definidas na entrevista.

    **Critérios:** definidos na entrevista.

    **Orçamento:** definido na entrevista.

    ### dados

    **Arquivo:** `testes-produto/dados`

    **Ferramentas:** definidas na entrevista.

    **Critérios:** definidos na entrevista.

    **Orçamento:** definido na entrevista.

    ### segurança

    **Arquivo:** `testes-produto/seguranca`

    **Ferramentas:** definidas na entrevista.

    **Critérios:** definidos na entrevista.

    **Orçamento:** definido na entrevista.

    ### frontend

    **Arquivo:** `testes-produto/frontend`

    **Ferramentas:** definidas na entrevista.

    **Critérios:** definidos na entrevista.

    **Orçamento:** definido na entrevista.

    ## Agregador

    **Arquivo:** `testes-produto`

    Chama as suítes definidas acima e consolida o relatório.
    `status` é `fail` se qualquer suíte falhar.
    """
)


def _append_scaffold(
    destination: Path,
    *,
    marker: str,
    template: str,
    created_message: str,
    existing_message: str,
) -> str:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.touch(exist_ok=True)
    content = destination.read_text(encoding="utf-8")
    if marker in content.splitlines():
        return existing_message.format(destination=destination)
    destination.write_text(content + template, encoding="utf-8")
    return created_message.format(destination=destination)


def scaffold_doc(destination: Path) -> str:
    """Cria README e a especificação de testes em docs/specs/testes/."""

    doc_result = _append_scaffold(
        destination,
        marker="### Definição de Escopo",
        template=DOC_TEMPLATE,
        created_message="Scaffold do /doc/README.md criado em: {destination}",
        existing_message=(
            "Scaffold do /doc/README.md já existe em {destination}. Nada a fazer."
        ),
    )
    tests_destination = (
        destination.parent / "specs" / "testes" / "testes-validacao-produto.md"
    )
    tests_result = _append_scaffold(
        tests_destination,
        marker="# Testes de Validação de Produto",
        template=TESTES_ESPECIALIDADE_TEMPLATE,
        created_message=(
            "Scaffold de Testes de Validação de Produto criado em: {destination}"
        ),
        existing_message=(
            "Scaffold de Testes de Validação de Produto já existe em "
            "{destination}. Nada a fazer."
        ),
    )
    return f"{doc_result}\n{tests_result}"


def scaffold_testes_produto(destination: Path) -> str:
    """Cria os índices de documentação e testes sem duplicar seções."""

    _append_scaffold(
        destination,
        marker="## Diretrizes e Regras de Produto",
        template=DIRETRIZES_REGRAS_TEMPLATE,
        created_message=(
            "Índice das Diretrizes e Regras de Produto criado em: {destination}"
        ),
        existing_message=(
            "Índice das Diretrizes e Regras de Produto já existe em "
            "{destination}. Nada a fazer."
        ),
    )
    return _append_scaffold(
        destination,
        marker="### Testes de Validação de Produto",
        template=TESTES_PRODUTO_TEMPLATE,
        created_message="Scaffold de testes-produto criado em: {destination}",
        existing_message=(
            "Scaffold de testes-produto já existe em {destination}. Nada a fazer."
        ),
    )


def _usage() -> str:
    return (
        "Uso: opencode-scaffold-mapa [--doc <path>] [--testes-produto <path>]\n"
        "  --doc <path>             Scaffold do /doc/README.md\n"
        "  --testes-produto <path>  Scaffold da tabela de testes no AGENTS.md\n"
        "  (sem flags, caminho posicional = --doc)\n"
    )


def run(
    arguments: Sequence[str],
    *,
    output: TextIO,
    error: TextIO,
) -> int:
    doc_destination: str | None = None
    testes_produto_destination: str | None = None
    index = 0
    if arguments and not arguments[0].startswith("--"):
        doc_destination = arguments[0]
        index = 1

    while index < len(arguments):
        argument = arguments[index]
        if argument in {"--doc", "--testes-produto"}:
            index += 1
            if index >= len(arguments) or arguments[index].startswith("--"):
                error.write(_usage())
                return 1
            if argument == "--doc":
                doc_destination = arguments[index]
            else:
                testes_produto_destination = arguments[index]
        else:
            error.write(_usage())
            return 1
        index += 1

    if doc_destination is None and testes_produto_destination is None:
        error.write(_usage())
        return 1

    if doc_destination is not None:
        output.write(scaffold_doc(Path(doc_destination)) + "\n")
    if testes_produto_destination is not None:
        output.write(
            scaffold_testes_produto(Path(testes_produto_destination)) + "\n"
        )
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Executa o entrypoint `opencode-scaffold-mapa`."""

    return run(
        list(sys.argv[1:] if argv is None else argv),
        output=sys.stdout,
        error=sys.stderr,
    )


if __name__ == "__main__":
    raise SystemExit(main())
