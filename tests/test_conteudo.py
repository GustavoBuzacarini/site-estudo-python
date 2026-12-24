import unittest

from plataforma import corretor
from plataforma.conteudo import NIVEIS
from plataforma.conteudo.explicacoes import EXPLICACOES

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
