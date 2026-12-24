import contextlib
import io
import os
import re
import tempfile
import unittest

from plataforma import corretor
from plataforma.conteudo import NIVEIS
from plataforma.conteudo.explicacoes import EXPLICACOES
from plataforma.conteudo.videos import VIDEOS

TODOS = [e for _, _, lista in NIVEIS for e in lista]


class Conteudo(unittest.TestCase):
    def test_niveis(self):
        """@spec:AC-001 três níveis em ordem, cada um com várias lições"""
        self.assertEqual([t for _, t, _ in NIVEIS], ["Iniciante", "Intermediário", "Difícil"])
        for _, _, lista in NIVEIS:
            self.assertGreaterEqual(len(lista), 5)
        self.assertEqual(len({e["id"] for e in TODOS}), len(TODOS))

    def test_campos(self):
        """@spec:AC-002 toda lição tem explicação, exemplo, enunciado, dificuldade e 3 dicas"""
        for e in TODOS:
            with self.subTest(e["id"]):
                self.assertTrue(e["licao"] and e["exemplo"] and e["enunciado"])
                self.assertIn(e["dificuldade"], ("fácil", "médio", "difícil"))
                self.assertGreaterEqual(len(e["dicas"]), 3)

    def test_explicacoes(self):
        """@spec:AC-011 toda solução tem explicação"""
        self.assertEqual(set(EXPLICACOES), {e["id"] for e in TODOS})
        self.assertTrue(all(EXPLICACOES.values()))

    def test_exemplos_das_aulas(self):
        """@spec:AC-012 todo exemplo de código da aula roda e mostra exatamente a saída escrita"""
        aqui = os.getcwd()
        for e in TODOS:
            texto = "\n".join((e["licao"], e["exemplo"], e["enunciado"]))
            for codigo, saida in re.findall(r"```python\n(.*?)```(?:\s*```saida\n(.*?)```)?", texto, re.S):
                with self.subTest(e["id"], codigo=codigo), tempfile.TemporaryDirectory() as pasta:
                    escrito = io.StringIO()
                    os.chdir(pasta)
                    try:
                        with contextlib.redirect_stdout(escrito):
                            exec(codigo, {"__name__": "aula"})
                    finally:
                        os.chdir(aqui)
                    self.assertEqual(escrito.getvalue().rstrip("\n"), saida.rstrip("\n"))

    def test_aulas_completas(self):
        """@spec:AC-012 toda aula tem explicação longa, resumo, problema resolvido e exercício com tarefa"""
        for e in TODOS:
            with self.subTest(e["id"]):
                self.assertGreater(len(e["licao"].split()), 300)
                self.assertIn("## Resumo", e["licao"])
                self.assertIn("**O problema:**", e["exemplo"])
                self.assertIn("## Como pensar", e["exemplo"])
                self.assertIn("## O que fazer", e["enunciado"])

    def test_videos(self):
        """@spec:AC-013 toda lição tem um vídeo do YouTube com título, canal e endereço válido"""
        self.assertEqual(set(VIDEOS), {e["id"] for e in TODOS})
        for titulo, canal, video in VIDEOS.values():
            self.assertTrue(titulo and canal)
            self.assertRegex(video, r"^[\w-]{11}$")

    def test_solucoes_ficam_verdes(self):
        """@spec:AC-003 toda solução de referência fica verde com parabéns"""
        for e in TODOS:
            with self.subTest(e["id"]):
                r = corretor.corrigir(e, e["solucao"])
                self.assertEqual(r["nivel"], "verde", r)
                self.assertIn("Parabéns", r["mensagem"])

    def test_inicial_fica_vermelho(self):
        """@spec:AC-005 enviar o código inicial sem mexer fica vermelho"""
        for e in TODOS:
            with self.subTest(e["id"]):
                self.assertEqual(corretor.corrigir(e, e["inicial"])["nivel"], "vermelho")
