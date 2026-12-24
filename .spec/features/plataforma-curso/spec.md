# Spec: Plataforma de Curso Eng-IA

> feature: plataforma-curso
> status: implementada

Documentos: [PRD](prd.md) · [ADR](adr.md) · [TDD](design.md) · [Pesquisa](research.md) · [Spec](spec.md) · [Tarefas](tasks.md)

## Contexto

Um iniciante quer aprender Python praticando, rumo a Engenheiro de IA.

## Histórias

### US-001 — Estudar por níveis
Como aluno, quero lições organizadas com exercícios, para evoluir passo a passo.

#### AC-001 — O curso tem três níveis em ordem
- **Dado** o site aberto
- **Quando** vejo o menu
- **Então** aparecem Iniciante, Intermediário e Difícil, cada um com várias lições

#### AC-002 — Toda lição tem explicação, exercício, dificuldade e dicas
- **Dado** uma lição qualquer
- **Quando** eu a abro
- **Então** vejo explicação, exemplo, enunciado, dificuldade e há pelo menos 3 dicas

#### AC-012 — Aula completa antes do exercício
- **Dado** uma lição qualquer
- **Quando** eu a abro
- **Então** vejo, nesta ordem, a explicação completa, um problema resolvido com o raciocínio e um exercício com um problema real; os exemplos da aula mostram exatamente o que o código produz; o que eu já tinha concluído continua concluído

#### AC-013 — Vídeo para complementar
- **Dado** a explicação de uma lição
- **Quando** quero ver o tema em vídeo
- **Então** há um link que abre no YouTube, com título e canal

#### AC-014 — Feedback da lição
- **Dado** uma lição aberta
- **Quando** marco opções ou escrevo um comentário e salvo
- **Então** a opinião fica guardada no computador, com a lição e a data

### US-002 — Ter o código corrigido
Como aluno, quero que meu código seja executado e avaliado, para saber se acertei.

#### AC-003 — Resposta certa fica verde
- **Dado** uma solução correta
- **Quando** envio
- **Então** vejo parabéns com fundo verde

#### AC-004 — Quase certo fica laranja com dicas do ajuste
- **Dado** um código que erra por pouco
- **Quando** envio
- **Então** o fundo fica laranja e a tela diz o que ajustar

#### AC-005 — Muito errado fica vermelho
- **Dado** um código vazio ou que falha na maior parte
- **Quando** envio
- **Então** o fundo fica vermelho e a tela lista o que falta

#### AC-007 — Código travado ou pedido de outro site não derruba nada
- **Dado** um loop infinito, ou um pedido vindo de outro site
- **Quando** chega ao servidor
- **Então** o loop é interrompido com aviso e o pedido estranho é recusado

### US-003 — Receber dicas no meu tempo
Como aluno, quero pensar antes de cada dica, para aprender de verdade.

#### AC-006 — Uma dica nova a cada 2 minutos
- **Dado** o botão de dicas ativado
- **Quando** passam 2, 4, 6 minutos
- **Então** é liberada uma dica por intervalo, e antes dos 2 minutos nenhuma

#### AC-010 — Próxima dica na hora, se o aluno quiser
- **Dado** as dicas já ativadas
- **Quando** clico em "Próxima dica agora"
- **Então** a dica seguinte aparece sem espera, e a contagem de 2 minutos recomeça para a próxima

#### AC-011 — Resultado depois de todas as dicas
- **Dado** todas as dicas já liberadas
- **Quando** clico em "Ver resultado"
- **Então** vejo o exercício resolvido e explicado, sem mudar meu código nem meu progresso; antes da última dica o resultado não é liberado

### US-004 — Acompanhar e estudar com conforto
Como aluno, quero ver meu progresso num site confortável, para continuar de onde parei.

#### AC-008 — O progresso fica salvo
- **Dado** um exercício já resolvido
- **Quando** reabro o site
- **Então** ele continua marcado como concluído, mesmo que eu envie algo errado depois

#### AC-009 — Tema confortável claro e escuro
- **Dado** o site aberto
- **Quando** uso o botão de tema
- **Então** alterno entre escuro e claro, ambos sem branco ou preto puros

## Fora de escopo

- Contas, publicação na internet, correção por IA paga.

## Suposições

| ID | Suposição | Status | Resolução |
|---|---|---|---|
| ASM-001 | "Passar 2 min" conta do clique no botão de dicas, e a 1ª dica só aparece depois disso | confirmada | é o texto literal do pedido |
| ASM-002 | Git, Docker e FastAPI podem ser conferidos sem executar, avisando na tela | confirmada | decorre da escolha "grátis, local", sem instalar nada |

## Perguntas em aberto

Nenhuma.
