<!-- TEMPLATE: especificação própria das suítes de validação do
     projeto-alvo. Fica em docs/specs/testes/ e é referenciada pela
     Especificação do Produto e pelo AGENTS.md. -->
# Testes de Validação de Produto

## Contrato das Suítes

Scripts por especialidade e o agregador `testes-produto`.
Interface JSON: `{ status, findings[] }`. Exit 0 = pass,
exit 1 = fail. Sem argumentos.

As suítes validam o produto inteiro, não alterações individuais de um
agente. São executadas na execução final do ciclo de desenvolvimento,
depois de todas as construções e revisões, sobre o conjunto acumulado de
alterações, e em processos de CI/CD para verificar a qualidade completa
do produto. Não são ferramenta de trabalho individual por agente.

A pasta `testes-produto/` fica na raiz do repositório; os caminhos em
`**Arquivo:**` são relativos à raiz.

O agregador chama as suítes definidas nas Especialidades e consolida o
relatório. Falha se qualquer suíte falhar. 

Critérios, orçamento e ferramentas saem da definição das Diretrizes e
Regras de Produto.
Fingerprint e cache ficam em `testes-produto/target/` e não são
versionados.

**PROIBIDO:** bypassar, comentar, remover ou condicionar qualquer
verificação. Ferramenta ausente não justifica remoção. Reporte o
finding com instrução de instalação.

## Dois níveis de teste

1. **Testes da aplicação:** validam o conjunto acumulado de alterações
   do ciclo. Testes locais durante a Construção podem orientar o trabalho,
   mas não substituem a execução final; a execução final, completa e
   demorada, também não substitui os testes locais simples e não deve ser
   repetida a cada correção pequena. As suítes e o agregador
   `testes-produto` executam somente depois de todas as construções e
   revisões. Se encontrarem problemas, o fluxo retorna à Construção, passa
   pela Revisão e só então executa os testes finais novamente.
   Depois de duas execuções finais com falha, antes da terceira execução, a
   situação é apresentada ao humano, que decide entre realizar uma nova
   rodada ou fazer outra intervenção. A regra vale para qualquer falha, e a
   intervenção não permite avançar sem a aprovação dos testes.
2. **Testes dos scripts de teste:** os scripts de suíte e o agregador
   são código e têm testes próprios em `testes-produto/tests/`.
   Eles rodam somente quando esses scripts mudam, nunca no ciclo
   normal de desenvolvimento.

## Especialidades

As especialidades abaixo são a configuração padrão do template. O humano
pode renomear, adicionar ou remover especialidades por projeto; cada
especialidade define seu script de suíte, suas ferramentas e seus
critérios. O agregador chama as suítes aqui definidas.

As operações de lint dependem da plataforma e da forma de desenvolvimento e são
definidas na personalização, em **Ferramentas** por especialidade.

### backend

**Arquivo:** `testes-produto/backend`

**Descrição:** Testes e análise do backend.

**O que deve conter:**
- Comandos de teste do projeto (unitários + integração)
- Relatório de cobertura de testes
- Análise estática, se o projeto tiver
- Specs executáveis da especialidade, quando aplicável

**Ferramentas:** definidas na entrevista

**Critérios:** definidos na entrevista

**Orçamento:** tetos da entrevista; ver interface padronizada

### dados

**Arquivo:** `testes-produto/dados`

**Descrição:** Validação de schema e modelo de dados.

**O que deve conter:**
- Validação de existência de documentos de especificação
- Validação de sintaxe do modelo (DBML ou equivalente)
- Conferência entre modelo e schema atual
- Specs executáveis da especialidade, quando aplicável

**Ferramentas:** definidas na entrevista

**Critérios:** definidos na entrevista

**Orçamento:** tetos da entrevista; ver interface padronizada

### segurança

**Arquivo:** `testes-produto/seguranca`

**Descrição:** Segurança, secrets, dependências e OWASP.

**O que deve conter:**
- Secrets scan no repositório
- Auditoria de dependências
- Verificação de vulnerabilidades conhecidas
- Specs executáveis da especialidade, quando aplicável

**Ferramentas:** definidas na entrevista

**Critérios:** definidos na entrevista

**Orçamento:** tetos da entrevista; ver interface padronizada

### frontend

**Arquivo:** `testes-produto/frontend`

**Descrição:** Testes, lint, build e acessibilidade do frontend.

**O que deve conter:**
- Testes frontend
- Lint e build
- Verificação de acessibilidade
- Cobertura da suíte de UI, se houver
- `pa11y`, `axe-core` ou ambos: a entrevista decide
- Specs executáveis da especialidade, quando aplicável

**Ferramentas:** definidas na entrevista

**Critérios:** definidos na entrevista

**Orçamento:** tetos da entrevista; ver interface padronizada

## Agregador

**Arquivo:** `testes-produto`

Chama as suítes definidas nas Especialidades e consolida o relatório.
`status` é `fail` se qualquer suíte falhar. Não reabre entrevista nem
inventa check.
