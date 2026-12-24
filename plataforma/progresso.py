"""Guarda o progresso em um arquivo JSON local."""
import json
import threading
from pathlib import Path

ORDEM = {"vermelho": 1, "laranja": 2, "verde": 3}


class Progresso:
    def __init__(self, caminho, versao=1):
        self.caminho = Path(caminho)
        self.versao = versao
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
        """De uma versão antiga do exercício, só o status vale."""
        item = self.dados.get(exercicio_id, {})
        if item and item.get("versao", 1) != self.versao:
            return {"status": item["status"], "antigo": True} if "status" in item else {}
        return dict(item)

    def _item(self, exercicio_id):
        """Item pronto para gravar; o que era da versão antiga fica guardado em "anterior"."""
        item = self.dados.setdefault(exercicio_id, {"versao": self.versao})
        if item.get("versao", 1) != self.versao:
            novo = {"versao": self.versao, "anterior": item}
            if "status" in item:
                novo["status"] = item["status"]
            self.dados[exercicio_id] = item = novo
        return item

    def registrar_envio(self, exercicio_id, nivel, codigo):
        with self.trava:
            item = self._item(exercicio_id)
            item["tentativas"] = item.get("tentativas", 0) + 1
            item["codigo"] = codigo
            if ORDEM[nivel] > ORDEM.get(item.get("status"), 0):
                item["status"] = nivel
            self._salvar()

    def adiantar_dicas(self, exercicio_id, calcular):
        """Só vale para dicas já ativadas; calcular recebe o início atual."""
        with self.trava:
            item = self.dados.get(exercicio_id, {})
            if "dicas_inicio" in item and item.get("versao", 1) == self.versao:
                item["dicas_inicio"] = calcular(item["dicas_inicio"])
                self._salvar()

    def iniciar_dicas(self, exercicio_id, agora):
        with self.trava:
            item = self._item(exercicio_id)
            item.setdefault("dicas_inicio", agora)
            self._salvar()
            return item["dicas_inicio"]
