<!-- TEMPLATE: seção completa de Diretrizes e Regras de Produto gravada no
     AGENTS.md do projeto-alvo. Reúne o índice dos artefatos do produto,
     a referência à especificação de testes e as Instruções por Agente. -->
## Diretrizes e Regras de Produto

Consulte a [Especificação do Produto](docs/README.md), parte das
Diretrizes e Regras de Produto, antes de planejar ou implementar mudanças
neste projeto.

Os documentos abaixo formam as Diretrizes e Regras de Produto:

- `docs/README.md`: Especificação do Produto. Define o escopo, os elementos
  de especificação e as regras de documentação.
- `docs/specs/testes/testes-validacao-produto.md`: especificação das suítes de validação,
  seus critérios, limites, ferramentas e formato de saída.
- Esta seção do `AGENTS.md`: índice dos documentos e Instruções por Agente
  aplicáveis ao projeto.

### Testes de Validação de Produto

A especificação das suítes fica no arquivo independente
`docs/specs/testes/testes-validacao-produto.md`. Esta subseção contém apenas a
referência ao arquivo, não reproduz suas suítes, seus critérios ou seus
scripts.

Consulte a especificação em
[`docs/specs/testes/testes-validacao-produto.md`](docs/specs/testes/testes-validacao-produto.md).

### Instruções por Agente

Toda vez que um agente desta seção for utilizado, ele deve
consultar a subseção com seu nome antes de executar a tarefa.
Deve procurar instruções específicas para aquela utilização e
cumpri-las quando existirem. A consulta vale para quem o
acionou.

`SEM INSTRUÇÕES A PEDIDO DO HUMANO` significa que não há
instrução adicional. Esta seção não contém o contrato detalhado
das suítes de teste.

#### devflow

**Níveis de esforço (effort) por fase**

Ao iniciar o Fluxo, use o mapa abaixo como padrão em cada spawn e registre-o
no Arquivo de Planejamento, junto do mapa de modelos. Se o harness não permitir
definir o esforço por chamada, informe o humano antes de iniciar e siga com o
esforço padrão do harness.

| Fase | Agente | Esforço |
| --- | --- | --- |
| Inicialização | `devflow` | low |
| Inicialização | `curador-produto` (verificar diretrizes) | medium |
| Planejamento | `eng-software` | medium |
| Planejamento | `front` | medium |
| Planejamento | `dba` | medium |
| Planejamento | `sec` | high |
| Planejamento | `qa` | medium |
| Revisão do plano | `rev` | high |
| Construção | todos (`dba`, `front`, `eng-software`) | low |
| Revisão da construção | `rev` | high |
| Correção de achado (qualquer fase) | qualquer especialista | medium |
| Testes | `qa` | low |
| Testes | `sec` (roteiro manual) | medium |
| Testes | `curador-produto` (validar evidência) | medium |
| Finalização | `curador-produto` e `eng-software` | medium |

O `devflow` roteia o Fluxo inteiro em low. Agente ou fase sem linha no mapa
usa medium.

**Ajustes**

Em cada tarefa, siga o mapa. Se você achar que a tarefa exige mais ou menos
esforço do que o definido (por exemplo, escopo vago, mudança trivial ou código
crítico), sugira a mudança ao humano antes do spawn, com o motivo em uma
frase. Só altere o esforço depois da aprovação e registre a alteração no
Arquivo de Planejamento. O humano também pode alterar qualquer linha do mapa a
qualquer momento, e a mudança vale a partir do próximo spawn.

#### eng-software

Sempre execute os testes automatizados relacionados às modificações feitas
por você para verificar se ocorreu alguma regressão. Corrija imediatamente
qualquer erro encontrado.

#### dba

SEM INSTRUÇÕES A PEDIDO DO HUMANO

#### front

Sempre execute os testes automatizados relacionados às modificações feitas
por você para verificar se ocorreu alguma regressão. Corrija imediatamente
qualquer erro encontrado.

#### sec

SEM INSTRUÇÕES A PEDIDO DO HUMANO

#### qa

SEM INSTRUÇÕES A PEDIDO DO HUMANO

#### rev

Na revisão, valide a proporção de níveis de teste da suíte do escopo
revisado contra a pirâmide de testes da skill `test-driven-development`
(unit ~80%, integration ~15%, E2E ~5%); carregue a skill para o guia de
classificação. Aceite desvio de até 10 pontos percentuais por nível
(unit ≥ 70%, integration ≤ 25%, E2E ≤ 15% do total). Fora dessas faixas,
reporte como achado, sem corrigir e sem executar suíte; a decisão de
ajustar a suíte é do humano.

#### curador-produto

SEM INSTRUÇÕES A PEDIDO DO HUMANO
