# Plataforma de Curso Eng-IA

Curso de Python para praticar no seu computador (US-001). São 24 lições em três níveis.

## Como abrir

No Windows, dê dois cliques em `iniciar.bat`, ou no PowerShell, dentro desta pasta:

    py app.py

O site abre em http://127.0.0.1:8000. Para parar, Ctrl+C. Não precisa instalar nada além do Python.

## Como funciona

- **Enviar**: verde (certo), laranja (quase), vermelho (falta bastante).
- **Dicas**: a primeira chega 2 minutos após o clique, depois uma a cada 2 minutos. Se não quiser esperar, use **Próxima dica agora**.
- **Ver resultado**: aparece depois da última dica e mostra o exercício resolvido e explicado. Não altera seu código nem conclui a lição.
- Exercícios de Python são executados. Git, Docker e FastAPI são conferidos pela leitura, sem executar.
- A correção é por testes prontos, sem IA: um erro incomum recebe apenas o teste que falhou.
- O progresso fica em `progresso.json`.

Seu código roda de verdade no seu computador, sem caixa de areia: não cole código de desconhecidos.

## Testes

    py tests/run_tap.py

O plano do projeto está em `.spec/`.
