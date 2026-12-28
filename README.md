# Site de Estudo Python

Plataforma para aprender Python do zero, entendendo os conceitos na prática.

## O que tem
- Aulas com explicações e exemplos
- Problemas resolvidos
- Exercícios com dicas passo a passo

## Tecnologias
Python, HTML, CSS e JavaScript

São 24 lições em três níveis (US-001).

## Como rodar

No Windows, dê dois cliques em `iniciar.bat`, ou no PowerShell, dentro desta pasta:

    py app.py

O site abre em http://127.0.0.1:8000. Para parar, Ctrl+C. Não precisa instalar nada além do Python.

## Cada lição

1. **Entenda**: explicação completa, com exemplos e erros comuns, e um vídeo do YouTube para quem preferir assistir.
2. **Problema resolvido**: um caso real, com o raciocínio passo a passo.
3. **Sua vez**: uma história com um problema para você resolver.

O texto das lições fica em `plataforma/conteudo/aulas/`, um arquivo por lição.

## Como funciona

- **Enviar**: verde (certo), laranja (quase), vermelho (falta bastante).
- **Dicas**: a primeira chega 2 minutos após o clique, depois uma a cada 2 minutos. Se não quiser esperar, use **Próxima dica agora**.
- **Ver resultado**: aparece depois da última dica e mostra o exercício resolvido e explicado. Não altera seu código nem conclui a lição.
- Exercícios de Python são executados. Git, Docker e FastAPI são conferidos pela leitura, sem executar.
- A correção é por testes prontos, sem IA: um erro incomum recebe apenas o teste que falhou.
- O progresso fica em `progresso.json`.
- **Dar feedback desta lição**: sua opinião fica em `avaliacoes.json`. Peça ao Claude para ler e melhorar as lições.

Seu código roda de verdade no seu computador, sem caixa de areia: não cole código de desconhecidos.

## Testes

    py tests/run_tap.py

O plano do projeto está em `.spec/`.
