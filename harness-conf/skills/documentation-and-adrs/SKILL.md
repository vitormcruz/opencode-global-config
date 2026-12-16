---
name: documentation-and-adrs
description: >
  Use ao tomar decisão arquitetural relevante, escolher entre abordagens
  concorrentes, adicionar ou alterar API pública, entregar feature que muda
  comportamento visível ao usuário, ou integrar novos membros e agentes ao
  time. Documenta o porquê das decisões, não só o quê (ADRs, CHANGELOG,
  docs técnicas).
  Triggers: "ADR", "architectural decision record", "decision record",
  "document this decision", "why did we", "trade-offs", "alternatives
  considered", "CHANGELOG", "technical docs", "onboarding docs", "README",
  "record decision", "context for future engineers", "decision log",
  "docs/adr/", "runbook", "system design doc", "esboço de diagrama",
  "diagrama definitivo".
---

# Documentação e ADRs

Documente decisões, não só código. Código mostra o que foi construído;
documentação captura o porquê: contexto, restrições e trade-offs que
levaram à decisão. É esse contexto que orienta humanos e agentes futuros
no codebase.

## Documentação inline

Comente o porquê, nunca o quê:

```typescript
// Ruim: repete o código
// Incrementa o contador em 1
counter += 1;

// Bom: explica intenção não óbvia
// Rate limit usa janela deslizante: reset na borda da janela,
// não em cronograma fixo, para impedir rajada nas bordas
if (now - windowStart > WINDOW_SIZE_MS) {
  counter = 0;
  windowStart = now;
}
```

- Não deixe TODO do que deve ser feito agora: faça agora.
- Não deixe código comentado: delete (o git guarda o histórico).
- Gotcha conhecido? Documente inline, onde importa:

```typescript
/**
 * Chamar antes do primeiro render; depois da hidratação causa flash
 * de conteúdo sem estilo (theme context indisponível no SSR).
 * Rationale completo: ADR-003.
 */
export function initializeTheme(theme: Theme): void {
  // ...
}
```

## ADRs

Escreva ADR para decisão técnica cara de reverter: escolha de framework
ou dependência relevante, modelagem de dados, estratégia de
autenticação, arquitetura de API (REST vs GraphQL vs tRPC), ferramentas
de build, hosting e infraestrutura.

Use a pasta e a numeração definidas pelo projeto. Neste repositório, consulte
`docs/README.md`: guarde ADRs em `docs/adr/` com numeração sequencial e use
Concordion-Markdown. Todo ADR novo exige uma asserção executável.

```markdown
# ADR-000X: <decisão>

- **Status:** Aceita
- **Data:** YYYY-MM-DD
- **Escopo:** <sistemas ou módulos afetados>

## Contexto
Requisitos e restrições que motivam a decisão.

## Decisão
A decisão tomada.

## Consequências
Efeitos práticos da decisão.

## Alternativas consideradas
Para cada alternativa: prós, contras e motivo da rejeição.

## Asserções executáveis
A fixture Concordion expõe um método de verificação e o veredito agregado.
- [Executar as verificações deste ADR](#execute=executarVerificacoes()).
- O veredito esperado é [pass](#assertEquals=veredito).
```

Ciclo: `PROPOSED → ACCEPTED → (SUPERSEDED ou DEPRECATED)`.

- Nunca delete ADR antigo: ele é o contexto histórico.
- A decisão mudou? Escreva um novo ADR que cita e substitui o anterior.

## Esboço e diagrama definitivo

- No planejamento, produza um esboço curto do diagrama proposto e
  copie o esboço no arquivo de planejamento; não crie arquivo
  provisório de documentação para o esboço. Em fluxo orquestrado,
  entregue o esboço pronto no retorno, e quem apresenta na conversa
  é o agente que conversa com o humano; em sessão direta,
  apresente-o na conversa.
- Na construção, produza o diagrama definitivo no formato definido
  pela Especificação do Produto do projeto; o esboço é descartado.
- Mudança de alto nível que altere o diagrama acordado é sempre
  apresentada ao humano para validação.
- Quando o projeto adota artefato de diagrama gerado (ex: a partir
  dos ADRs), regenere o artefato em vez de editá-lo manualmente.

## Disciplina de escrita

- Um conceito por item; frase curta; glossário fixo, sem sinônimos
  para o mesmo termo.
- Todo critério de aceite verificável, com identificador estável.
- EARS é referência opcional para regras condicionais complexas.
- Sem formulários longos: campos só quando a informação é necessária.
- Toda especificação produzida ou alterada é sempre apresentada ao
  humano para validação; auto-revisão do agente não substitui essa
  validação.

## APIs públicas

- TypeScript: documentação inline junto dos tipos (`@param`, `@returns`,
  `@throws`, `@example`).
- REST: spec OpenAPI/Swagger como fonte única do contrato.

## README

Todo projeto cobre, nesta ordem: descrição de um parágrafo; Quick Start
(clone, install, env, run); tabela de comandos; arquitetura com links
para os ADRs; contribuição (padrões de código, fluxo de PR).

## CHANGELOG

Para features entregues, formato Keep a Changelog, com data de release e
referência do issue:

```markdown
## [1.2.0] - 2026-01-20
### Added
- Task sharing entre membros do time (#123)
### Fixed
- Tasks duplicadas ao clicar rápido em criar (#125)
```

## Documentação para agentes

- **CLAUDE.md / rules files**: convenções do projeto que o agente segue.
- **Specs**: mantenha atualizadas para o agente construir o certo.
- **ADRs**: evitam re-decidir o que já foi decidido.
- **Gotchas inline**: impedem o agente de cair em armadilha conhecida.

## Anti-racionalizações

| Racionalização | Realidade |
|---|---|
| "O código é autodocumentado" | Código mostra o quê; não o porquê, as alternativas rejeitadas nem as restrições. |
| "Escrevo docs quando a API estabilizar" | API estabiliza mais rápido com docs; o doc é o primeiro teste do design. |
| "Ninguém lê docs" | Agentes leem. Engenheiros futuros leem. |
| "Comentário fica desatualizado" | Comentário de porquê é estável; de quê, não. Escreva só o primeiro. |

## Red flags

- Decisão arquitetural sem rationale escrito.
- API pública sem doc nem tipos.
- README que não explica como rodar o projeto.
- Código comentado em vez de deletado.
- TODO com semanas de idade.
- Zero ADRs em projeto com escolhas arquiteturais.

## Verificação

- [ ] ADR para toda decisão arquitetural significante
- [ ] README com Quick Start, comandos e arquitetura
- [ ] APIs com parâmetros e retornos documentados
- [ ] Gotchas conhecidos documentados inline
- [ ] Nenhum código comentado
- [ ] Rules files (CLAUDE.md etc.) atualizados
- [ ] Especificação produzida ou alterada apresentada ao humano
      para validação
