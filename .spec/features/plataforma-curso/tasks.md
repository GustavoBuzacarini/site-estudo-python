# Tasks: Plataforma de Curso Eng-IA

> feature: plataforma-curso

Documentos: [PRD](prd.md) · [ADR](adr.md) · [TDD](design.md) · [Pesquisa](research.md) · [Spec](spec.md) · [Tarefas](tasks.md)

## T-001 — Corretor, dicas e progresso [concluida]

- Refs: AC-003, AC-004, AC-005, AC-006, AC-008
- Arquivos: plataforma/__init__.py, plataforma/corretor.py, plataforma/executor.py, plataforma/dicas.py, plataforma/progresso.py, tests/test_motor.py, tests/run_tap.py

## T-002 — Lições e exercícios [concluida]

- Refs: AC-001, AC-002
- Arquivos: plataforma/conteudo/__init__.py, plataforma/conteudo/_base.py, plataforma/conteudo/iniciante.py, plataforma/conteudo/intermediario.py, plataforma/conteudo/dificil.py, tests/test_conteudo.py

## T-003 — Servidor e interface [concluida]

- Refs: AC-007, AC-009
- Arquivos: app.py, plataforma/servidor.py, plataforma/web/index.html, plataforma/web/style.css, plataforma/web/app.js, tests/test_servidor.py

## T-004 — Guia de uso e prova final [concluida]

- Refs: US-001
- Arquivos: README.md, iniciar.bat

## T-005 — Botão de dica imediata [concluida]

- Refs: AC-010
- Arquivos: plataforma/dicas.py, plataforma/progresso.py, plataforma/servidor.py, plataforma/web/app.js, tests/test_servidor.py, README.md

## T-006 — Botão de resultado [concluida]

- Refs: AC-011
- Arquivos: plataforma/conteudo/explicacoes.py, plataforma/servidor.py, plataforma/web/app.js, tests/test_conteudo.py, tests/test_servidor.py, README.md

## T-007 — Aulas completas, problemas reais e vídeos [concluida]

- Refs: AC-012, AC-013
- Arquivos: plataforma/conteudo/aulas/, plataforma/conteudo/_base.py, plataforma/conteudo/iniciante.py, plataforma/conteudo/intermediario.py, plataforma/conteudo/dificil.py, plataforma/conteudo/explicacoes.py, plataforma/conteudo/videos.py, plataforma/corretor.py, plataforma/progresso.py, plataforma/web/, tests/

## T-008 — Feedback da lição [concluida]

- Refs: AC-014
- Arquivos: plataforma/avaliacoes.py, plataforma/servidor.py, plataforma/web/, .gitignore, tests/test_servidor.py
