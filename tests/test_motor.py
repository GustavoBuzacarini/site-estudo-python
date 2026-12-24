import tempfile
import unittest
from pathlib import Path

from plataforma import corretor, dicas
from plataforma.conteudo import por_id
from plataforma.progresso import Progresso


def cor(exercicio_id, codigo):
    return corretor.corrigir(por_id(exercicio_id), codigo)


class Correcao(unittest.TestCase):
    def test_quase(self):
        """@spec:AC-004 erro pequeno fica laranja e diz o que ajustar"""
        casos = {
            "um limite errado": ("ini-if", "def situacao(nota):\n    if nota > 7:\n        return 'aprovado'\n    elif nota >= 5:\n        return 'recuperação'\n    return 'reprovado'"),
            "print no lugar de return": ("ini-funcoes", "def preco_final(preco, desconto=0):\n    print(preco - preco * desconto / 100)"),
            "faltou dois-pontos": ("ini-if", "def situacao(nota)\n    return 'aprovado'"),
            "sem o recurso pedido": ("ini-for", "def soma_pares(n):\n    return sum(range(2, n + 1, 2))"),
            "docker quase": ("dif-docker", "FROM python:3.13\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . ."),
        }
        for nome, (exercicio, codigo) in casos.items():
            with self.subTest(nome):
                r = cor(exercicio, codigo)
                self.assertEqual(r["nivel"], "laranja", r)
                self.assertTrue(r["dicas"])

    def test_muito_errado(self):
        """@spec:AC-005 erro grande fica vermelho"""
        for codigo in ("", "def situacao(nota):\n    return 'x'", "xyz("):
            with self.subTest(codigo):
                self.assertEqual(cor("ini-if", codigo)["nivel"], "vermelho")

    def test_comentario_nao_engana(self):
        """@spec:AC-005 comando escrito só em comentário não conta"""
        r = cor("int-git", "# git init\n# git add .\nls")
        self.assertEqual(r["nivel"], "vermelho", r)

    def test_loop(self):
        """@spec:AC-007 laço infinito é interrompido com aviso"""
        r = cor("ini-while", "def dias_para_meta(meta):\n    while True:\n        pass\ndias_para_meta(1)")
        self.assertIn("5 segundos", r["dicas"][0])


class Dicas(unittest.TestCase):
    def test_intervalo(self):
        """@spec:AC-006 nenhuma dica antes de 2 minutos e uma a cada intervalo"""
        lista = ["a", "b", "c"]
        for passado, quantas in ((0, 0), (119, 0), (120, 1), (240, 2), (360, 3), (9999, 3)):
            with self.subTest(passado):
                self.assertEqual(dicas.estado(lista, 1000, 1000 + passado)["liberadas"], lista[:quantas])
        self.assertFalse(dicas.estado(lista, None, 0)["ativo"])


class Salvar(unittest.TestCase):
    def test_persiste(self):
        """@spec:AC-008 o progresso fica salvo e um erro depois não apaga o verde"""
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta, "p.json")
            p = Progresso(caminho)
            p.registrar_envio("x", "verde", "certo")
            p.registrar_envio("x", "vermelho", "errado")
            self.assertEqual(Progresso(caminho).ler("x")["status"], "verde")
            caminho.write_text("{quebrado", encoding="utf-8")
            self.assertEqual(Progresso(caminho).ler("x"), {})
