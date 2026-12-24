"""Formato de um exercício."""


def ex(id, titulo, dificuldade, licao, exemplo, enunciado, inicial, solucao, dicas,
       testes=(), requer=(), tipo="python", nome="", checagens=()):
    return dict(id=id, titulo=titulo, dificuldade=dificuldade, licao=licao, exemplo=exemplo,
                enunciado=enunciado, inicial=inicial, solucao=solucao, dicas=list(dicas),
                testes=list(testes), requer=list(requer), tipo=tipo, nome=nome,
                checagens=list(checagens))
