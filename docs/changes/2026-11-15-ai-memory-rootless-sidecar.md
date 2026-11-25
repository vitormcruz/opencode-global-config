# ai-memory em Docker rootless com proxy sidecar

Encerrado em 2026-11-15.

## Resumo

Provisionamento do serviço `ai-memory` em Docker rootless mantendo o
isolamento de rede do desenho anterior: um proxy sidecar `alpine/socat`
pinado por digest publica a porta do MCP exclusivamente em
`127.0.0.1:49374`, na rede `ai-memory-publish` dedicada, e repassa TCP
puro ao servidor isolado na rede `ai-memory-internal`, sem rota de saída.
Os dois containers rodam com hardening completo (`--cap-drop=ALL`,
`no-new-privileges`, `--read-only`; servidor com `--user 0` e volume
`/data` preservado), o modo root permanece inalterado e o rollback remove
proxy, servidor e redes mantendo os dados. O endpoint volta à URL
canônica do loopback, com fallback bridge só no modo root. O ciclo também
resolveu o baseline de ambiente da suíte de testes: JDK user-space sem
bit de execução no `lib/jspawnhelper` (reparo idempotente do instalador),
bloco `bootstrap-path` do profile que sobrescrevia entradas (passou a
acumular), bibliotecas do Chromium extraídas em user-space com herança de
ambiente escopada ao processo de teste, e diagnóstico padronizado do CLI
`doc_extract` para PDF sem texto.

## Participantes

- humano (vitor medina): decisões e aprovações (escopo do sidecar, pin da
  imagem, hardening dos containers, política de execução de testes,
  resolução do baseline de ambiente, janela destrutiva do rollback,
  autorização da finalização)
- devflow: orquestração do ciclo (glm-5.3)
- eng-software: implementação, correções e commits (glm-5.3 no
  planejamento; glm-5.3-flash na construção e nos reparos)
- qa: plano e execuções do agregador de testes (glm-5.3-flash)
- sec: requisitos de segurança, análise da imagem e roteiros manuais em
  máquina real (glm-5.3)
- rev: revisões do plano, da construção e da resolução do baseline
  (glm-5.3)
- curador-produto: diretrizes, curadoria da spec de segurança e validação
  da evidência final (glm-5.3)

## Especificações e artefatos tocados

`docs/adr/0013-ai-memory-rootless-sidecar.md` (nova; supersede a
ADR-0008, que ganhou nota de supersession), `docs/specs/Seguranca.md`
(requisito SEC-22 ampliado), `docs/adr/diagrama-c4-l1.md` a
`diagrama-c4-l3.md` (regenerados),
`docs/adr/0002-testes-integracao-modelo-onpremises.md` (roteiro manual
com critério de classificação dos resultados), `README.md` (dependências:
Bibliotecas do Chromium; seção ai-memory),
`src/opencode_config/bootstrap/ai_memory.py`,
`src/opencode_config/lib/browser_runtime.py`,
`src/opencode_config/cli/doc_extract.py`,
`src/opencode_config/bootstrap/installers/core.py`,
`src/opencode_config/lib/config.py`, `tests/` (provisionamento,
browser_runtime, conftest, doc_extract), `src/test/groovy/`
(`Adr0013Fixture` nova; `SegurancaFixture` estendida), `build.gradle`,
`backlog/escoposEmAberto.md` (novo). Commits de referência: `29f71f5c`
(baseline do plano), `84d8d907` (pin do sidecar), `2ef2f0f5` (ADR-0013),
`e7e1a504` (reparo do JDK), `38cd2713` (bootstrap-path acumulativo),
`6d241548` e `a6c27852` (resolução do baseline de ambiente), `b1097f56`
(dependências no README), `2f0fbe8c` (estado final executado).

## Evidência final

Quarta execução final do agregador `testes-produto`: `"status":"pass"`,
exit 0, zero findings (evolução 5 → 3 → 1 → 0 ao longo da fase de
testes). Suíte pytest 1152 passed, 0 failed, 1 skipped de plataforma
declarado; cobertura 86,46% (mínimo de 70%). Concordion backend exit 0 e
seguranca verde (Adr0006 2/0, Adr0008 4/0, Adr0013 3/0, Seguranca 15/0);
PSScriptAnalyzer, gitleaks, pip-audit e bandit sem finding. Evidência
validada pelo curador-produto; revisão de encerramento OK.
