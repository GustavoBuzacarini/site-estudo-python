# Constituição — v1.0.0

## P-001 [DEVE] Todo requisito tem prova executável
- verificação(gate): intrínseca ao audit

## P-002 [DEVE] O servidor só atende o próprio computador
- verificação(obrigatório): `127\.0\.0\.1` em `plataforma/servidor.py`

## P-003 [DEVE] Código do aluno sempre roda com limite de tempo
- verificação(obrigatório): `timeout=` em `plataforma/corretor.py`
