# TDD: Plataforma de Curso Eng-IA

> feature: plataforma-curso
> status: revisado

Documentos: [PRD](prd.md) · [ADR](adr.md) · [TDD](design.md) · [Pesquisa](research.md) · [Spec](spec.md) · [Tarefas](tasks.md)

## 1. Identificação e responsáveis
Autor: Claude. Dono do produto: o cliente. v1, 2026-12-24.
## 2. Contexto e sistema atual
Projeto novo, pasta vazia.
## 3. Problema e motivação
Praticar Python com retorno imediato, sem custo (PRD).
## 4. Escopo e não objetivos
AC-001 a AC-014. Fora: contas, nuvem, IA paga.
## 5. Solução e arquitetura
app.py sobe plataforma/servidor.py em 127.0.0.1. conteudo/ guarda lições; corretor.py avalia; dicas.py calcula liberação; progresso.py grava progresso.json; web/ é a interface.
API: GET /api/curso; GET /api/dicas?id=; POST /api/enviar {id,codigo}; POST /api/dicas/iniciar {id}; POST /api/dicas/adiantar {id} (recua o início para liberar a próxima; só com as dicas já ativadas); GET /api/solucao?id= (recusa com 403 até a última dica ser liberada); POST /api/avaliar {id,opcoes,comentario} (grava em avaliacoes.json).
Texto das lições em conteudo/aulas/<id>.md (explicação, exemplo, exercício); vídeos em conteudo/videos.py.
Versão dos exercícios (conteudo/_base.py): quando muda, o status continua valendo e o código e as dicas antigos ficam guardados em "anterior".
Níveis: verde = todos os testes e requisitos; laranja = metade ou mais, falta só um requisito, imprimiu em vez de retornar, erro de digitação com a estrutura presente, ou tempo esgotado; vermelho = o resto.
## 6. Riscos e mitigação
| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Outro site chamar o servidor local e executar código | baixa | alto | só 127.0.0.1; valida Host, Origin e Content-Type |
| Loop infinito | média | médio | subprocesso com limite de tempo |
| Código do aluno apagar arquivos | baixa | alto | roda em pasta temporária, mas NÃO é caixa de areia; só rodar código próprio |
## 7. Plano de implementação
T-001 a T-004 em [tasks.md](tasks.md), em sequência.
## 8. Segurança e privacidade
Sem login nem dados pessoais. Progresso fica só no computador. Ver seção 6.
## 9. Estratégia de testes
unittest com saída TAP (tests/run_tap.py); cada AC tem teste; toda solução de referência deve dar verde e todo código inicial não.
## 10. Operação e observabilidade
Erros do servidor no terminal. Sem telemetria.
## 11. Reversão e recuperação
Git local; apagar progresso.json zera o progresso; arquivo corrompido é guardado como .corrompido.
## 12. Métricas de sucesso
Exercícios verdes / total.
## 13. Glossário e domínios
Lição = explicação + um exercício. Status = não iniciado, vermelho, laranja ou verde (guarda o melhor).
## 14. Alternativas e decisões
Ver [ADR](adr.md).
## 15. Dependências e compatibilidade
Python 3.11+, navegador atual. Nenhum pacote externo.
## 16. Performance e capacidade
Um usuário. Limite de 5 s por execução; envio limitado a 100 KB.
## 17. Migração e implantação
Não aplicável: projeto novo e local.
## 18. Perguntas e suposições
Ver [spec](spec.md).
## 19. Marcos e acompanhamento
Uma entrega: plataforma utilizável.
## 20. Revisão e rastreabilidade
PRD, ADR, TDD, spec, tarefas, testes. Revisão do autor em 2026-12-24.
