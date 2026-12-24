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
            "um limite errado": ("ini-if", "def calcular_frete(valor, distancia):\n    if valor > 200:\n        return 0\n    elif distancia <= 5:\n        return 8\n    elif distancia <= 15:\n        return 15\n    return 25"),
            "print no lugar de return": ("ini-funcoes", "def preco_final(preco, desconto=0, frete=15):\n    print(preco - preco * desconto / 100 + frete)"),
            "faltou dois-pontos": ("ini-if", "def calcular_frete(valor, distancia)\n    return 0"),
            "sem o recurso pedido": ("ini-for", "def calcular_comissao(vendas):\n    return sum(v * 0.05 for v in vendas if v >= 100)"),
            "contas prontas em vez de operadores": ("ini-operadores", "convidados = 137\nsalgados = 1096\ncaixas = 91\navulsos = 4\ncusto = 2742\npor_convidado = 20.01"),
            "teste sem o limite": ("int-testes", "def frete_gratis(valor):\n    return valor >= 200\ndef test_a():\n    assert frete_gratis(300)\ndef test_b():\n    assert not frete_gratis(10)"),
            "docker quase": ("dif-docker", "FROM python:3.13\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . ."),
        }
        for nome, (exercicio, codigo) in casos.items():
            with self.subTest(nome):
                r = cor(exercicio, codigo)
                self.assertEqual(r["nivel"], "laranja", r)
                self.assertTrue(r["dicas"])

    def test_muito_errado(self):
        """@spec:AC-005 erro grande fica vermelho"""
        for codigo in ("", "def calcular_frete(valor, distancia):\n    return 'x'", "xyz("):
            with self.subTest(codigo):
                self.assertEqual(cor("ini-if", codigo)["nivel"], "vermelho")

    def test_comentario_nao_engana(self):
        """@spec:AC-005 comando escrito só em comentário não conta"""
        r = cor("int-git", "# git init\n# git add .\nls")
        self.assertEqual(r["nivel"], "vermelho", r)

    def test_loop(self):
        """@spec:AC-007 laço infinito é interrompido com aviso"""
        r = cor("ini-while", "def meses_para_meta(meta, deposito):\n    while True:\n        pass\nmeses_para_meta(1, 1)")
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

    def test_exercicio_novo(self):
        """@spec:AC-012 exercício refeito mantém o concluído, sem misturar código e dicas antigos"""
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta, "p.json")
            velho = Progresso(caminho)
            velho.iniciar_dicas("x", 1000)
            velho.registrar_envio("x", "verde", "código antigo")
            novo = Progresso(caminho, 2)
            self.assertEqual(novo.ler("x"), {"status": "verde", "antigo": True})
            novo.registrar_envio("x", "vermelho", "código novo")
            lido = Progresso(caminho, 2).ler("x")
            self.assertEqual((lido["status"], lido["codigo"]), ("verde", "código novo"))
            self.assertNotIn("dicas_inicio", lido)
            self.assertEqual(lido["anterior"]["codigo"], "código antigo")
