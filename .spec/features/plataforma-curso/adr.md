# ADR: Python padrão, servidor local e corretor por testes

> feature: plataforma-curso
> status: revisado

Documentos: [PRD](prd.md) · [ADR](adr.md) · [TDD](design.md) · [Pesquisa](research.md) · [Spec](spec.md) · [Tarefas](tasks.md)

## Identificação e contexto
Decisão de 2026-12-24, domínio único (curso). Atende PRD AC-001 a AC-009.

## Restrições e regras anteriores
Site em Python; correção grátis e local (resposta do cliente). Sem decisões anteriores.

## Alternativas consideradas
| Opção | Ganho | Custo |
|---|---|---|
| Biblioteca padrão (http.server) | nada para instalar | rotas escritas à mão |
| FastAPI | tema do próprio curso | precisa baixar pacotes antes de começar |
| Correção por IA (API Claude) | entende qualquer erro | paga; recusada |

## Decisão e justificativa
Biblioteca padrão; HTML/CSS/JS sem framework; correção por testes em subprocesso + análise da árvore do código (ast). FastAPI, Git e Docker são conferidos por análise, sem executar, e a tela avisa.

## Consequências e riscos
As dicas e mensagens são escritas previamente: erros fora do previsto recebem só o teste que falhou. O código do aluno roda com as permissões dele (ver [TDD](design.md)).

## Validade, revisão e substituição
Revisar se o cliente quiser correção por IA, uso por várias pessoas ou publicação.

## Respostas e aprovação
"Grátis, local (Recomendado)" — cliente, 2026-12-24.
