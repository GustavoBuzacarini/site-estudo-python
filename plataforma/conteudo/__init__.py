"""Todas as lições, organizadas por nível."""
from .dificil import LICOES as DIFICIL
from .iniciante import LICOES as INICIANTE
from .intermediario import LICOES as INTERMEDIARIO

NIVEIS = [("iniciante", "Iniciante", INICIANTE),
          ("intermediario", "Intermediário", INTERMEDIARIO),
          ("dificil", "Difícil", DIFICIL)]

_POR_ID = {e["id"]: e for _, _, lista in NIVEIS for e in lista}


def por_id(exercicio_id):
    return _POR_ID.get(exercicio_id)
