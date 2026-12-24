# PRD: Plataforma de Curso Eng-IA

> feature: plataforma-curso
> status: revisado

Documentos: [PRD](prd.md) · [ADR](adr.md) · [TDD](design.md) · [Pesquisa](research.md) · [Spec](spec.md) · [Tarefas](tasks.md)

## Pedido original do cliente

Em 2026-12-24, no chat: "Quero que faça um site para eu aprender python, como uma plataforma de curso mesmo, voce me ensina os comandos basicos para iniciantes, depois intermediarios e dificeis, cada ensino um exercicio que voce recomenda fazer para fixar na mete [...] quero este site bem orgazinado, um tema confortavel para estudar [...] faça ele em python [...] exercicios tendo status de dificuldade [...] ao enviar, quero que voce analise o código execute ele, e confirme para mim se esta tudo correto [...] fundo verde [...] por pouco [...] fundo laranja [...] fundo vermelho quando errei bastante [...] botao de dicas [...] 2 min para pensar [...] dando este intervalo de 2 min por dica. Crie uma pasta chamada: \"Plataforma de Curso Eng-IA\"".

Trecho registrado pelo motor:

> Quero que faça um site para eu aprender python, como uma plataforma de curso mesmo, voce me ensina os comandos basicos para iniciantes, depois intermediarios e dificeis, cada ensino um exercicio [...] ao enviar, quero que voce analise o código execute ele, e confirme [...] fundo verde [...] laranja [...] vermelho [...] botao de dicas [...] 2 min [...]

## Problema, público e contexto

Um estudante iniciante quer virar Engenheiro de IA. O primeiro passo é Python (incluindo async, tipagem, testes, Git, APIs REST/FastAPI e Docker), praticando em vez de só ler.

## Resultados desejados e métricas

Resultado: estudar e praticar no próprio computador. Métrica: exercícios com resultado verde sobre o total (mostrada na tela). Linha de base: 0.

## Requisitos e prioridades

| Requisito | Origem | Prioridade | Critérios |
|---|---|---|---|
| Lições em 3 níveis, cada uma com exercício | pedido | alta | AC-001, AC-002 |
| Dificuldade e status por exercício | pedido | alta | AC-002, AC-008 |
| Correção executando o código, verde/laranja/vermelho | pedido | alta | AC-003, AC-004, AC-005 |
| Dicas a cada 2 minutos | pedido | alta | AC-006 |
| Organizado, tema confortável | pedido | alta | AC-009 |

Pedido adicional do cliente, no chat: "as vezes preciso saber da dica na hora, entoa quero que após ativar a dica, se eu quiser a dica ja sem esperar o tempo tenha um proximo botão para me dar a dica imediata". Critério: AC-010.

Outro pedido do cliente, no chat: "após ter feito todas as dicas, quero que tenha botão de resultado do exercicio, após pressionar ele fara o exercicio como pedido". Critério: AC-011.

Outros pedidos do cliente, no chat: "quero que de uma explicação [...] detalhada, como no padrão dos cursos [...] outro botão como feedback do exercicio [...] uma mini historia/problema para resolver, quero exercicio para resolver problemas reais. Então primeiro uma explicação completa [...] depois um exemplo de um problema, e ai sim o exercicio" e "procure no youtube um video daquele tema explicando [...] só colocar o link". Critérios: AC-012, AC-013, AC-014.

## Escopo e exclusões

Uso individual, local. Fora: contas, publicação na internet, correção por IA paga (recusada pelo cliente).

## Regras de produto e domínios

Projeto novo; não há PRD/ADR anteriores.

## Dependências, riscos e suposições

Python 3.11+ instalado. Riscos e suposições na [spec](spec.md) e no [TDD](design.md).

## Validação com o cliente

2026-12-24, pergunta nativa. Correção: "Grátis, local (Recomendado)". Pasta: "Área de Trabalho (Recomendado)".
