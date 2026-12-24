# Registro de alterações com critérios objetivos

Encerrado em 2026-12-23.

## Resumo

O registro do ciclo de desenvolvimento ganhou critérios objetivos. Cada registro tem agora teto de 50 linhas,
estrutura fixa (resumo e pessoas humanas com o papel que exerceram) e uma lista clara do que não entra:
detalhes de execução, agentes e modelos usados, hashes de commit e caminhos de código. A regra completa está
na [Especificação do Produto](../README.md).

O motivo é simples: sem critério, cada registro saía com a profundidade que o ciclo inventasse, e quem
chegava depois não sabia o que esperar do arquivo. Com a regra escrita, o registro vira fonte previsível do
que mudou no produto e por quê.

A conferência faz parte da regra: tamanho e conteúdo proibido são conferidos antes de commitar o registro e
o índice, e um teste automatizado do repositório cobre o teto, a estrutura e o conteúdo proibido. O
[Framework de Desenvolvimento Agêntico](../specs/framework-desenvolvimento-agentico.md) ganhou o parágrafo
do registro e o passo de conclusão do fluxo alinhados; o
[template da Especificação do Produto](../../harness-conf/templates/doc-readme-template.md) de projetos
novos e os dois prompts que conduzem o ciclo foram alinhados à regra.

## Pessoas

- humano (vitor medina): decisões e aprovações.

O plano do ciclo, com decisões e evidências, está preservado no histórico do
git em `plan/registro-alteracoes-criterios-objetivos.md`.
