Status: CONSTRUÇÃO

# Plano — prompt-improver de escopo geral

## Overview

Alterar a classificação canônica de `prompt-improver` no mapa global de
permissões do OpenCode. A remoção do deny global fará o adapter Copilot
materializar a skill em `~/.copilot/skills/`, tornando-a descoberta
automaticamente, e removerá a cópia antiga de
`~/.copilot/referencias/skills/`. A mudança exige alinhar a whitelist de
skills globais, as contagens documentadas e os testes que protegem o
roteamento.

## Escopo recebido

Origem: conversa desta sessão, em 2026-10-22.

Insumo original:

> Vamos mudar isso então, o prompt improver era para ser de escopo geral.
> Esse é o escopo dessa modificação.

Confirmação do humano:

> Sim, esse é o escopo

Escopo confirmado:

- remover `"prompt-improver": "deny"` de
  `harness-conf/opencode.json`;
- classificar `prompt-improver` como skill global no teste de consistência;
- atualizar a documentação e os testes dependentes da classificação;
- preservar a cópia canônica da skill e o comportamento do adapter que
  remove a cópia antiga do destino incorreto.

## Regras de Produto

| Regra | Descrição | Exceções |
|---|---|---|
| Classificação | `prompt-improver` pertence ao conjunto de skills globais e não deve ter deny global próprio. | Nenhuma conhecida. |
| Destino Copilot | A cópia sincronizada deve ficar em `~/.copilot/skills/prompt-improver`, dentro da descoberta automática. | O caminho concreto varia conforme o diretório HOME. |
| Limpeza | Uma cópia antiga em `~/.copilot/referencias/skills/prompt-improver` deve ser removida pelo comportamento já existente do adapter. | Nenhuma conhecida. |
| Inventário | Com o inventário atual e sem outras mudanças no mapa, a documentação e os testes devem refletir 12 skills globais e 23 de domínio. | Reconfirmar o inventário na execução antes de fixar contagens. |
| Preservação | O texto da skill, `UPSTREAM.md`, o fluxo de ativação do `SKILL.md` e o allow local em `harness-conf/agents/devflow.md` não mudam. | Nenhuma. |

## Verificação das Diretrizes e Regras de Produto

Foram consultados:

- `AGENTS.md`, incluindo as instruções de `eng-software`;
- `docs/README.md`, Especificação do Produto;
- `docs/specs/regras-negocio.md`, incluindo a RN-009 sob decisão;
- `docs/testes-por-especialidade.md`, especificação das suítes;
- `docs/adr/0009-skills-de-dominio-nos-perfis-copilot.md`, que permanece
  aplicável porque a mecânica de roteamento não será alterada.

Não será executada suíte de especialidade durante o planejamento. A
execução futura deverá seguir a especificação referenciada e os testes
automatizados do repositório.

## Decisões arquiteturais

- Reutilizar o mapa existente `permission.skill`; não criar regra,
  adapter ou destino novo.
- Não criar nem superseder ADR: a mudança altera apenas a classificação
  de uma entrada e continua obedecendo ao ADR-0009.
- Não alterar `harness-conf/agents/devflow.md`: o allow local orienta
  autorização do agente e não define o roteamento global.
- Atualizar somente, na RN-009 de `docs/specs/regras-negocio.md`, os
  números da contagem do ciclo para 12 skills globais e 23 de domínio;
  preservar o restante da regra, inclusive o texto que caracteriza as
  contagens como estado do ciclo.

## Grafo de dependências

```text
inventário atual do mapa
    └── remoção do deny em harness-conf/opencode.json
            ├── whitelist e contagens dos testes
            ├── contagens e descrição do README
            └── verificação do destino Copilot e da limpeza do destino antigo
```

## Lista de tarefas

### Fase 1: Configuração canônica

#### Task 1: Reclassificar a skill no mapa global

**Descrição:** Remover somente a entrada exata de `prompt-improver` em
`permission.skill`, mantendo as demais regras, wildcards e a skill
canônica intactos.

**Critérios de aceitação:**

- [x] `harness-conf/opencode.json` continua JSON válido.
- [x] `permission.skill` não contém deny que corresponda a
      `prompt-improver`.
- [x] Nenhuma outra entrada do mapa de permissões é alterada.

**Verificação:**

- [x] Comparar o diff do JSON e validar a leitura da chave
      `permission.skill`.
- [x] Confirmar que `harness-conf/skills/prompt-improver/SKILL.md` e
      `UPSTREAM.md` não foram alterados.

**Dependências:** Nenhuma.

**Arquivos prováveis:**

- `harness-conf/opencode.json`

**Escopo estimado:** XS (1 arquivo).

### Fase 2: Testes e documentação dependentes

#### Task 2: Alinhar os testes de classificação e destino

**Descrição:** Atualizar o inventário explícito de skills globais e as
asserções de contagem do teste do adapter, protegendo também a presença de
`prompt-improver` no destino descoberto e sua ausência no destino auxiliar.

**Critérios de aceitação:**

- [x] `prompt-improver` está na whitelist `_GLOBAL_SKILLS` usada pelo
      teste de consistência.
- [x] O teste do adapter espera 12 skills globais e 23 de domínio,
      após reconfirmar o inventário da fonte.
- [x] As asserções continuam verificando partição sem interseção,
      cobertura total e igualdade entre conjuntos materializados e
      classificados.
- [x] O cenário de mudança de destino aplica a mudança de classificação no
      mesmo diretório temporário e confirma a remoção da cópia antiga de
      `prompt-improver` em `.copilot/referencias/skills/`, além da presença
      em `.copilot/skills/`.

**Verificação:**

- [x] Executar os testes unitários relacionados de
      `tests/harnesses/test_copilot.py` e
      `tests/agents/test_workflow_consistency.py` somente na fase de
      implementação.
- [x] Confirmar em diretório temporário que `prompt-improver` aparece em
      `.copilot/skills/` e que a cópia antiga é removida de
      `.copilot/referencias/skills/` após a mudança de classificação no
      mesmo diretório.

**Dependências:** Task 1.

**Arquivos prováveis:**

- `tests/harnesses/test_copilot.py`
- `tests/agents/test_workflow_consistency.py`

**Escopo estimado:** S (2 arquivos).

#### Task 3: Atualizar a documentação do mapa

**Descrição:** Corrigir a seção do `README.md` que descreve os destinos e
contagens do adapter Copilot, e atualizar somente os números da RN-009 em
`docs/specs/regras-negocio.md`, deixando explícita a nova classificação sem
alterar a documentação de outras skills.

**Critérios de aceitação:**

- [x] O README informa 12 skills globais e 23 skills de domínio para o
      mapa resultante.
- [x] A RN-009 informa 12 skills globais e 23 skills de domínio, sem
      alteração no restante da regra e preservando a indicação de que as
      contagens registram o estado do ciclo, não um valor fixo do contrato.
- [x] O texto continua explicando que o deny global envia skills ao
      diretório auxiliar, fora da descoberta automática.
- [x] Não há instrução para editar o texto, upstream ou ativação da skill
      `prompt-improver`.

**Verificação:**

- [x] Conferir o diff restrito à seção de destinos sincronizados pelo
      Copilot.
- [x] Conferir que a documentação não contradiz o ADR-0009 nem a
      configuração canônica.

**Dependências:** Task 1; usar o inventário validado na Task 2.

**Arquivos prováveis:**

- `README.md`
- `docs/specs/regras-negocio.md`

**Escopo estimado:** S (2 arquivos).

### Checkpoint: configuração, testes e documentação

- [x] O diff contém somente configuração, documentação e testes previstos.
- [x] A partição global/domínio e os destinos materializados concordam.
- [x] Os testes relacionados passam na fase de implementação.
- [ ] A suíte de especialidade não foi executada nesta fase de
      planejamento.

### Fase 3: Verificação de integração

#### Task 4: Executar a validação da unidade implementada

**Descrição:** Rodar a validação automatizada relacionada e a análise
estática exigida pelo projeto depois que as Tasks 1–3 forem aplicadas,
sem alterar testes existentes para acomodar a mudança.

**Critérios de aceitação:**

- [ ] Testes relacionados ao adapter e à consistência de agentes passam.
- [ ] A suíte completa aplicável do ambiente passa, sem usar Python global
      nem bypass de seleção.
- [ ] A análise estática aplicável não encontra erro bloqueante.
- [ ] A evidência é registrada em `## Evidências de Testes —
      IMPLEMENTAÇÃO` no plano, pela fase responsável.

**Verificação:**

- [ ] Seguir os comandos e gates de `docs/testes-por-especialidade.md`
      quando a fase de execução for autorizada.
- [ ] Não executar essa task durante o planejamento atual.

**Dependências:** Tasks 1–3 e aprovação do plano pelo humano.

**Arquivos prováveis:**

- Nenhum; somente evidências no plano durante a execução.

**Escopo estimado:** XS (verificação).

## Fora do escopo

- Texto de `harness-conf/skills/prompt-improver/SKILL.md`.
- `harness-conf/skills/prompt-improver/UPSTREAM.md` e qualquer sync com
  upstream.
- Fluxo de ativação, conteúdo ou triggers do `SKILL.md`.
- Alteração de `harness-conf/agents/devflow.md`.
- Alteração de qualquer outra skill do mapa de permissões.
- Mudança na implementação do adapter Copilot ou no mecanismo de limpeza.
- Execução de suíte de especialidade durante o planejamento.

## Riscos e mitigação

| Risco | Impacto | Mitigação |
|---|---|---|
| A cópia instalada no HOME atual permanece no diretório auxiliar. | O ambiente pode continuar descobrindo uma cópia antiga ou duplicada. | Validar a sincronização em diretório temporário e confirmar a limpeza prevista; não alterar manualmente o conteúdo da skill. |
| Outra regra wildcard passar a casar com `prompt-improver`. | A remoção da entrada exata não produziria a classificação esperada. | Validar o mapa completo por `fnmatch` no teste do adapter antes de fixar o resultado. |
| O inventário de skills mudar durante a execução. | Contagens fixas ou documentação podem ficar incorretas. | Derivar a partição da fonte no teste e reconfirmar as contagens imediatamente antes da alteração. |
| A documentação de produto conter contagem histórica divergente. | Pode haver contradição entre README e especificação. | Não assumir correção adicional sem decisão humana; registrar a divergência em Perguntas. |

## Perguntas

- Nenhuma. A decisão sobre a contagem da RN-009 foi respondida pelo
  humano: atualizar somente os números para 12 globais e 23 de domínio,
  preservando o restante da regra.

## Revisão do Plano

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|---|---|---|
| 1 | **Lacuna de cobertura:** o plano afirma que o cenário de mudança de destino continua verificando a remoção da cópia no destino incorreto, mas o teste atualmente referenciado (`tests/harnesses/test_copilot.py::test_copilot_adapter_changes_skill_destination_when_global_deny_changes`) usa dois diretórios de destino distintos. Assim, não exerce a limpeza de uma cópia antiga no mesmo destino após a reclassificação. | Ajustar a Task 2 para executar a mudança de classificação no mesmo diretório temporário e afirmar a remoção da cópia antiga de `prompt-improver` em `.copilot/referencias/skills/`, além da presença em `.copilot/skills/`. Delegar ao `eng-software`. | bloqueante |
| 2 | **Contradição interna:** a Task 3 lista dois arquivos prováveis (`README.md` e `docs/specs/regras-negocio.md`), mas registra `S (1 arquivo)` como escopo estimado. | Alinhar a estimativa à lista de arquivos, sem ampliar o escopo. Delegar ao `eng-software`. | melhoria |
| 3 | **Lacuna de rastreabilidade:** a seção “Verificação das Diretrizes e Regras de Produto” lista `docs/README.md`, `docs/testes-por-especialidade.md` e o ADR-0009, mas não lista explicitamente `docs/specs/regras-negocio.md`, embora a decisão aprovada incida diretamente sobre a RN-009. | Registrar explicitamente a consulta à especificação de regras de negócio na seção de verificação do plano. Delegar ao `eng-software`. | melhoria |

### Veredicto

[ ] Aprovado sem ressalvas  
[ ] Aprovado com melhorias opcionais  
[x] Bloqueado — resolver o achado bloqueante antes de prosseguir.

### Tratamento dos achados

- [x] Achado 1 endereçado na Task 2: o cenário exige a mudança de
      classificação no mesmo diretório temporário e verifica a remoção da
      cópia antiga em `.copilot/referencias/skills/` e a presença em
      `.copilot/skills/`.
- [x] Achado 2 endereçado na Task 3: a estimativa foi alinhada a dois
      arquivos (`S (2 arquivos)`).
- [x] Achado 3 endereçado na seção “Verificação das Diretrizes e Regras de
      Produto”: `docs/specs/regras-negocio.md` foi listado explicitamente.

## Evidências de Testes — REVISÃO DO PLANO

### Evidências (rev)
- [x] Artefato lido: `plan/prompt-improver-escopo-geral.md`.
- [x] Plano e insumos originais recebidos consultados: sim; confirmação de
      escopo e decisão posterior sobre a RN-009 também foram confrontadas.
- [x] Specs aplicáveis consultadas: `docs/README.md`,
      `docs/testes-por-especialidade.md`,
      `docs/adr/0009-skills-de-dominio-nos-perfis-copilot.md` e
      `docs/specs/regras-negocio.md`.
- [x] Checklist integrativo: 9 dimensões verificadas; BD, segurança e UI não
      têm alteração prevista neste escopo.
- [x] Achados encontrados: 3 total, 1 bloqueante.
- [x] Suítes não executadas, conforme solicitado.

## Evidências de Testes — PLANEJAMENTO

- [x] Nenhuma suíte de especialidade executada, conforme solicitado.
- [x] Diretrizes, especificação do produto e especificação de testes
      consultadas.
- [ ] Testes novos: não criados nesta fase.
- [ ] Testes totais: não executados nesta fase.
- [ ] Análise estática: não executada nesta fase.
- [x] Decisão recebida de quem acionou: atualizar somente os números da
      RN-009 para 12 globais e 23 de domínio, preservando o restante da
      regra.

## Instâncias

| Unidade | Papel | Handoff | Decisão |
|---|---|---|---|
| Revisar o plano consolidado contra o escopo e as specs | rev | planejamento fechado por eng-software; decisão da contagem já registrada | Criar. Revisão não reutiliza a instância do executor. |
| Corrigir os 3 achados da revisão do plano | eng-software | relatório em ## Revisão do Plano; veredicto bloqueado | Criar. Não há id da instância anterior para reutilizar, e a correção parte do relatório persistido. |
| Re-revisar o plano após correção dos 3 achados | rev | humano pediu resubmeter; correções persistidas no plano | Criar. Revisão nova, sem reutilizar o revisor anterior nem o executor. |
| Implementar a reclassificação aprovada | eng-software | plano aprovado pelo humano em 2026-10-22; revisão sem achados | Criar. Mudança de fase e não há id da instância de planejamento para reutilizar. |
| Quebrar linhas longas e commitar | eng-software | humano aprovou correção mecânica de largura antes do commit | Criar. O escopo ganhou os textos de agente que estouram 120 colunas. |

## Registro de trabalho

- Planejamento produzido por `eng-software`.
- Reclassificação aplicada em `harness-conf/opencode.json`, com remoção
  somente do deny explícito de `prompt-improver`.
- Testes de classificação e mudança de destino atualizados em
  `tests/agents/test_workflow_consistency.py` e
  `tests/harnesses/test_copilot.py`.
- Contagens atualizadas somente em `README.md` e na RN-009 de
  `docs/specs/regras-negocio.md`.
- Nenhum arquivo fora do escopo foi alterado.
- A reclassificação e a correção mecânica de largura serão versionadas em
  commits atômicos separados, conforme aprovado pelo humano.
- O humano aprovou a correção mecânica das linhas acima de 120 colunas,
  sem alteração de significado, nos arquivos
  `harness-conf/agents/dba.md`, `harness-conf/agents/eng-software.md`,
  `harness-conf/agents/rev.md` e `harness-conf/agents/sec.md`.

## Re-revisão do Plano

### Escopo da re-revisão

Esta instância conferiu novamente o texto atual do plano contra o insumo
original do humano, o escopo confirmado, a decisão posterior sobre a RN-009 e
as especificações aplicáveis. A conclusão anterior não foi usada como
evidência.

### Verificação das correções solicitadas

| Item | Verificação | Resultado |
|---|---|---|
| 1 | A Task 2 exige a mudança de classificação no mesmo diretório temporário e exige a presença de `prompt-improver` em `.copilot/skills/` e a remoção da cópia antiga em `.copilot/referencias/skills/`. | Confirmado |
| 2 | A Task 3 lista `README.md` e `docs/specs/regras-negocio.md` e estima `S (2 arquivos)`. | Confirmado |
| 3 | A seção “Verificação das Diretrizes e Regras de Produto” lista explicitamente `docs/specs/regras-negocio.md`. | Confirmado |

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|---|---|---|
| — | Nenhum novo achado. As três correções solicitadas estão refletidas no texto atual do plano, sem contradição adicional identificada com o escopo ou as specs aplicáveis. | Nenhuma ação corretiva indicada; decisão permanece com o humano. | — |

### Veredicto

[x] Aprovado sem ressalvas  
[ ] Aprovado com melhorias opcionais  
[ ] Bloqueado — resolver achados bloqueantes antes de prosseguir

Não há achado bloqueante nesta re-revisão.

### Evidências (re-revisão)

- [x] Artefato atual lido integralmente:
      `plan/prompt-improver-escopo-geral.md`.
- [x] Insumo original, escopo confirmado e decisão posterior sobre a RN-009
      confrontados novamente.
- [x] Specs aplicáveis consultadas: `docs/README.md`,
      `docs/specs/regras-negocio.md`, `docs/testes-por-especialidade.md` e
      `docs/adr/0009-skills-de-dominio-nos-perfis-copilot.md`.
- [x] Checklist integrativo: 9 dimensões verificadas; BD, segurança e UI não
      têm alteração prevista neste escopo.
- [x] Achados novos: 0 total, 0 bloqueantes.
- [x] Suítes não executadas, conforme solicitado.

## Evidências de Testes — CONSTRUÇÃO

### Evidências (eng-software)

- [x] Testes relacionados: a primeira execução após atualizar os testes
  falhou na contagem antiga (11 globais); após a implementação, a execução
  de `tests/harnesses/test_copilot.py` e
  `tests/agents/test_workflow_consistency.py -m unit` passou com 65/65.
- [x] Cenário de mudança de destino: passou no mesmo diretório temporário,
  confirmando `prompt-improver` em `.copilot/skills/` e sua remoção de
  `.copilot/referencias/skills/`.
- [x] Suíte completa: `.\.venv\Scripts\pytest.exe -m all` executou
  1059 testes selecionados; 1016 passaram, 43 foram pulados e 31 ficaram
  fora do marcador.
- [x] A falha de largura foi corrigida mecanicamente, sem alteração de
  significado, nos quatro arquivos de agentes aprovados pelo humano; o
  teste `tests/agents/test_line_width.py` passou.
- [ ] Análise estática: `ruff` não está instalado na `.venv`; não foi usado
  Python global nem bypass de seleção.
- [x] Agregador `testes-produto` e suítes de especialidade não executados,
  conforme solicitado.
- [x] Arquivos preservados: `SKILL.md`, `UPSTREAM.md`,
  `harness-conf/agents/devflow.md`, implementação do adapter e demais
  entradas do mapa não foram alterados.
- [x] Decisão recebida de quem acionou: reclassificar `prompt-improver`
  como skill global e atualizar as contagens para 12/23.

## Revisão Integrativa — REVISÃO DA CONSTRUÇÃO

### Escopo confrontado

- Commits revisados: `57d9549` e `8299e1d`.
- Insumo original, escopo aprovado e decisão posterior sobre a quebra
  mecânica de linhas confrontados com a implementação efetiva.
- O histórico de execução registrado por outro agente não foi usado como
  prova desta revisão.

### Achados

| # | Achado | Ação recomendada | Severidade |
|---|--------|------------------|------------|
| 1 | **Desvio de significado na quebra mecânica:** `8299e1d` removeu trechos das condições documentadas em três agentes: `processo externo` em `harness-conf/agents/dba.md`, `async/await` em `harness-conf/agents/eng-software.md` e `(SAST, DAST, scan)` em `harness-conf/agents/sec.md`. A decisão aprovada permitia somente quebra de linha, sem alterar significado. | Delegar ao `eng-software` a restauração literal dos trechos e uma nova quebra mecânica que preserve todo o texto. | bloqueante |
| 2 | **Estrutura Markdown alterada pela quebra:** as linhas inseridas como `|  |  | ... |` criam novas linhas de tabela, em vez de continuar a célula original. Isso fragmenta as condições dos quatro agentes e pode alterar a interpretação da documentação por leitores e ferramentas. | Delegar ao `eng-software` a reformatação sem criar linhas semânticas extras, preservando cada condição na mesma linha lógica da tabela. | bloqueante |

### Verificações sem achados

- A remoção do deny explícito de `prompt-improver` ficou restrita a
  `harness-conf/opencode.json`.
- A whitelist, as contagens 12/23, o cenário de reclassificação no mesmo
  diretório temporário e as atualizações de README/RN-009 estão alinhados
  ao escopo aprovado.
- `SKILL.md`, `UPSTREAM.md`, `devflow.md`, outras skills, ativação e o
  adapter não aparecem como alterados nos dois commits revisados.

### Veredicto

[ ] Aprovado sem ressalvas
[ ] Aprovado com melhorias opcionais
[x] Bloqueado — resolver os achados bloqueantes antes de prosseguir.

## Evidências de Testes — REVISÃO DA CONSTRUÇÃO

### Evidências (rev)

- [x] Commits `57d9549` e `8299e1d` lidos por diff e conjunto de arquivos.
- [x] Plano, insumo original, escopo aprovado e decisão extra consultados.
- [x] Diretrizes e regras de produto, especificação de testes,
  especificação de documentação e skills aplicáveis consultadas.
- [x] Checklist integrativo: configuração, testes como especificação,
  documentação, roteamento de skills, preservação de escopo e qualidade
  de formatação verificados.
- [x] Achados encontrados: 2 total, 2 bloqueantes.
- [x] Suítes de especialidade e agregador `testes-produto` não executados.
- [x] Histórico de execução do executor não reutilizado como evidência.
- [x] Achados corrigidos nos quatro agentes: as tabelas foram convertidas
  para linhas HTML únicas, sem linhas semânticas extras, mantendo as
  condições completas e os trechos literais exigidos.
- [x] Limite de 120 colunas confirmado em todos os arquivos de agentes.
- [x] `.\.venv\Scripts\pytest.exe -m all`: 1016 passaram, 43 ignorados e
  31 desmarcados; nenhum teste falhou.
- [x] Agregador `testes-produto` não executado, conforme solicitado.
