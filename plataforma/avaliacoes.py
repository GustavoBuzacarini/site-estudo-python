"""Guarda a opinião do aluno sobre cada lição em um arquivo JSON local."""
import json
import threading
from pathlib import Path

OPCOES = ("Gostei", "Explicação confusa", "Explicação curta", "Exercício fácil demais",
          "Exercício difícil demais", "Faltou contexto", "Vídeo não ajudou")
MAXIMO = 2000


class Avaliacoes:
    def __init__(self, caminho):
        self.caminho = Path(caminho)
        self.trava = threading.Lock()

    def listar(self):
        if not self.caminho.exists():
            return []
        try:
            return json.loads(self.caminho.read_text(encoding="utf-8"))
        except ValueError:  # arquivo estragado: guarda uma cópia e recomeça
            self.caminho.replace(self.caminho.with_name(self.caminho.name + ".corrompido"))
            return []

    def registrar(self, exercicio_id, opcoes, comentario, quando):
        if (not isinstance(opcoes, list) or not isinstance(comentario, str)
                or any(o not in OPCOES for o in opcoes)):
            raise ValueError("avaliação inválida")
        comentario = comentario.strip()[:MAXIMO]
        if not opcoes and not comentario:
            raise ValueError("avaliação vazia")
        with self.trava:
            todas = self.listar()
            todas.append({"licao": exercicio_id, "quando": quando, "opcoes": opcoes, "comentario": comentario})
            temporario = self.caminho.with_name(self.caminho.name + ".tmp")
            temporario.write_text(json.dumps(todas, ensure_ascii=False, indent=1), encoding="utf-8")
            temporario.replace(self.caminho)
