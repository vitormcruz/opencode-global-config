# Validação de especificações com o humano

Encerrado em 2026-12-16.

## Resumo

Especificações produzidas ou alteradas por agentes agora passam, sempre, por
validação do humano antes de o trabalho avançar, porque a revisão interna do
agente não basta. A regra entrou no
[Framework](../specs/framework-desenvolvimento-agentico.md) e nos prompts dos
agentes capazes de especificar, no Planejamento e na Construção.

Quando o item pede diagrama, a conversa recebe um esboço curto no Planejamento
e o diagrama definitivo é gerado na Construção; mudança de alto nível que o
altere pede nova validação. O formato do diagrama fica a cargo da
[Especificação do Produto](../README.md) de cada projeto.

A escrita de especificações ganhou disciplina de estilo: um conceito por item,
frase curta, critério verificável e requisitos não funcionais com medida
objetiva. O threat model (perguntas de Shostack, tabela STRIDE) virou elemento
da Especificação do Produto.

## Pessoas

- humano (vitor medina): decisões e aprovações.

O plano do ciclo, com decisões e evidências, está preservado no histórico do
git em `plan/validacao-especificacoes-e-agents-global.md`.
