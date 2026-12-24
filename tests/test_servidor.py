import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from plataforma.servidor import criar_servidor


class Servidor(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.agora = 1000.0
        self.s = criar_servidor(0, Path(self.pasta.name, "p.json"), lambda: self.agora)
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.s.server_address[1]}"

    def tearDown(self):
        self.s.shutdown()
        self.s.server_close()
        self.pasta.cleanup()

    def pedir(self, caminho, corpo=None, cabecalhos=None):
        dados = json.dumps(corpo).encode() if corpo else None
        req = urllib.request.Request(self.url + caminho, dados, cabecalhos or {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, r.read().decode()
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode()

    def test_recusa_outro_site(self):
        """@spec:AC-007 pedido vindo de outro site é recusado"""
        corpo = {"id": "ini-print", "codigo": "print(1)"}
        for cabecalhos in ({"Content-Type": "application/json", "Origin": "http://exemplo.com"},
                           {"Content-Type": "text/plain"},
                           {"Content-Type": "application/json", "Host": "exemplo.com"}):
            with self.subTest(cabecalhos):
                self.assertEqual(self.pedir("/api/enviar", corpo, cabecalhos)[0], 403)

    def test_dicas_pela_api(self):
        """@spec:AC-006 pela API, a dica só chega depois de 2 minutos"""
        _, t = self.pedir("/api/dicas/iniciar", {"id": "ini-print"})
        self.assertEqual(json.loads(t)["liberadas"], [])
        self.agora += 121
        _, t = self.pedir("/api/dicas?id=ini-print")
        self.assertEqual(len(json.loads(t)["liberadas"]), 1)

    def test_dica_na_hora(self):
        """@spec:AC-010 depois de ativar, a próxima dica pode ser pedida sem esperar"""
        def dica(rota):
            return json.loads(self.pedir(rota, {"id": "ini-print"})[1])
        self.assertFalse(dica("/api/dicas/adiantar")["ativo"])  # sem ativar, não libera
        dica("/api/dicas/iniciar")
        e = dica("/api/dicas/adiantar")
        self.assertEqual((len(e["liberadas"]), e["proxima_em"]), (1, 120))
        self.agora += 50
        e = dica("/api/dicas/adiantar")
        self.assertEqual((len(e["liberadas"]), e["proxima_em"]), (2, 120))
        for _ in range(5):
            e = dica("/api/dicas/adiantar")
        self.assertEqual((len(e["liberadas"]), e["proxima_em"]), (e["total"], None))

    def test_resultado_depois_das_dicas(self):
        """@spec:AC-011 o resultado só é liberado depois da última dica e não muda o progresso"""
        rota, corpo = "/api/solucao?id=ini-print", {"id": "ini-print"}
        self.assertEqual(self.pedir(rota)[0], 403)
        self.pedir("/api/dicas/iniciar", corpo)
        for _ in range(4):
            status, t = self.pedir(rota)
            self.assertEqual(status, 403)
            self.assertNotIn("codigo", t)
            self.pedir("/api/dicas/adiantar", corpo)
        status, t = self.pedir(rota)
        self.assertEqual(status, 200)
        self.assertIn("PADARIA DO BAIRRO", json.loads(t)["codigo"])
        self.assertTrue(json.loads(t)["explicacao"])
        licao = json.loads(self.pedir("/api/curso")[1])["niveis"][0]["licoes"][0]
        self.assertEqual((licao["status"], licao["codigo"]), (None, None))
        self.assertEqual(self.pedir("/api/solucao?id=nao-existe")[0], 404)

    def test_avaliacao(self):
        """@spec:AC-014 o feedback da lição fica salvo, e um feedback vazio ou estranho é recusado"""
        rota = "/api/avaliar"
        for ruim in ({}, {"opcoes": ["Inventada"]}, {"opcoes": "Gostei"}, {"comentario": 5}, {"comentario": "  "}):
            with self.subTest(ruim):
                self.assertEqual(self.pedir(rota, {"id": "ini-print", **ruim})[0], 400)
        for texto in ("ótima aula", "de novo"):
            self.assertEqual(self.pedir(rota, {"id": "ini-print", "opcoes": ["Gostei"], "comentario": texto})[0], 200)
        salvo = json.loads(Path(self.pasta.name, "avaliacoes.json").read_text(encoding="utf-8"))
        self.assertEqual([(a["licao"], a["comentario"]) for a in salvo],
                         [("ini-print", "ótima aula"), ("ini-print", "de novo")])

    def test_curso_nao_vaza_respostas(self):
        """@spec:AC-002 a API entrega as lições sem soluções nem dicas"""
        status, t = self.pedir("/api/curso")
        self.assertEqual(status, 200)
        for campo in ('"solucao"', '"dicas"', '"testes"'):
            self.assertNotIn(campo, t)

    def test_pagina_e_temas(self):
        """@spec:AC-009 a página tem botão de tema e os dois temas sem preto ou branco puros"""
        self.assertIn('id="tema"', self.pedir("/")[1])
        css = self.pedir("/style.css")[1].lower()
        self.assertIn("data-tema=claro", css)
        for cor in ("#000;", "#000000", "#fff;", "#ffffff"):
            self.assertNotIn(cor, css)
