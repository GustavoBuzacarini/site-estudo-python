"""Formato de uma lição.

O texto fica em aulas/<id>.md, com três partes: explicação, exemplo e exercício.
"""
from pathlib import Path

AULAS = Path(__file__).with_name("aulas")
VERSAO = 2  # aumente quando os exercícios mudarem, para não misturar com respostas antigas


def ler_aula(id):
    texto = (AULAS / f"{id}.md").read_text(encoding="utf-8")
    licao, resto = texto.split("=== EXEMPLO ===")
    exemplo, enunciado = resto.split("=== EXERCICIO ===")
    return licao.strip(), exemplo.strip(), enunciado.strip()


def ex(id, titulo, dificuldade, inicial, solucao, dicas,
       testes=(), requer=(), tipo="python", nome="", checagens=()):
    licao, exemplo, enunciado = ler_aula(id)
    return dict(id=id, titulo=titulo, dificuldade=dificuldade, licao=licao, exemplo=exemplo,
                enunciado=enunciado, inicial=inicial, solucao=solucao, dicas=list(dicas),
                testes=list(testes), requer=list(requer), tipo=tipo, nome=nome,
                checagens=list(checagens))


def igual(nome, chamada, esperado):
    """Teste que compara o resultado de uma chamada com o esperado."""
    return (nome, f"obtido = {chamada}\nesperado = {esperado!r}\n"
                  "assert obtido == esperado, f'esperado {esperado!r}, obtido {obtido!r}'")
