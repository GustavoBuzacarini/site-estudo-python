"""Guarda o progresso em um arquivo JSON local."""
import json
import threading
from pathlib import Path

ORDEM = {"vermelho": 1, "laranja": 2, "verde": 3}


class Progresso:
    def __init__(self, caminho):
        self.caminho = Path(caminho)
        self.trava = threading.Lock()
        self.dados = {}
        if self.caminho.exists():
            try:
                self.dados = json.loads(self.caminho.read_text(encoding="utf-8"))
            except ValueError:  # arquivo estragado: guarda uma cópia e recomeça
                self.caminho.replace(self.caminho.with_name(self.caminho.name + ".corrompido"))

    def _salvar(self):
        temporario = self.caminho.with_name(self.caminho.name + ".tmp")
        temporario.write_text(json.dumps(self.dados, ensure_ascii=False, indent=1), encoding="utf-8")
        temporario.replace(self.caminho)

    def ler(self, exercicio_id):
        return dict(self.dados.get(exercicio_id, {}))

    def registrar_envio(self, exercicio_id, nivel, codigo):
        with self.trava:
            item = self.dados.setdefault(exercicio_id, {})
            item["tentativas"] = item.get("tentativas", 0) + 1
            item["codigo"] = codigo
            if ORDEM[nivel] > ORDEM.get(item.get("status"), 0):
                item["status"] = nivel
            self._salvar()

    def adiantar_dicas(self, exercicio_id, calcular):
        """Só vale para dicas já ativadas; calcular recebe o início atual."""
        with self.trava:
            item = self.dados.get(exercicio_id, {})
            if "dicas_inicio" in item:
                item["dicas_inicio"] = calcular(item["dicas_inicio"])
                self._salvar()

    def iniciar_dicas(self, exercicio_id, agora):
        with self.trava:
            item = self.dados.setdefault(exercicio_id, {})
            item.setdefault("dicas_inicio", agora)
            self._salvar()
            return item["dicas_inicio"]
