"""Servidor local: entrega o site e a API. Atende somente o próprio computador."""
import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from . import corretor, dicas
from .avaliacoes import OPCOES, Avaliacoes
from .conteudo import NIVEIS, por_id
from .conteudo._base import VERSAO
from .conteudo.explicacoes import EXPLICACOES
from .conteudo.videos import VIDEOS
from .progresso import Progresso

WEB = Path(__file__).with_name("web")
ARQUIVOS = {"/": ("index.html", "text/html"), "/style.css": ("style.css", "text/css"),
            "/app.js": ("app.js", "text/javascript")}
MAXIMO = 100_000


def curso(progresso):
    """Lições para o navegador, sem testes, dicas ou soluções."""
    niveis = []
    for nivel_id, titulo, lista in NIVEIS:
        licoes = []
        for e in lista:
            salvo = progresso.ler(e["id"])
            licao = {c: e[c] for c in ("id", "titulo", "dificuldade", "licao", "exemplo",
                                       "enunciado", "inicial", "tipo")}
            licao["status"] = salvo.get("status")
            licao["codigo"] = salvo.get("codigo")
            licao["antigo"] = salvo.get("antigo", False)
            video = VIDEOS.get(e["id"])
            licao["video"] = video and {"titulo": video[0], "canal": video[1],
                                        "link": "https://www.youtube.com/watch?v=" + video[2]}
            licoes.append(licao)
        niveis.append({"id": nivel_id, "titulo": titulo, "licoes": licoes})
    return {"versao": VERSAO, "opcoes": OPCOES, "niveis": niveis}


def criar_servidor(porta=8000, arquivo_progresso="progresso.json", relogio=time.time):
    progresso = Progresso(arquivo_progresso, VERSAO)
    avaliacoes = Avaliacoes(Path(arquivo_progresso).with_name("avaliacoes.json"))

    class Pedido(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def responder(self, codigo, corpo, tipo="application/json"):
            if not isinstance(corpo, bytes):
                corpo = json.dumps(corpo, ensure_ascii=False).encode("utf-8")
            self.send_response(codigo)
            self.send_header("Content-Type", tipo + "; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(corpo)

        def confiavel(self):
            porta_real = self.server.server_address[1]
            validos = {f"127.0.0.1:{porta_real}", f"localhost:{porta_real}"}
            origem = self.headers.get("Origin")
            return (self.headers.get("Host") in validos
                    and (origem is None or urlparse(origem).netloc in validos))

        def estado_dicas(self, exercicio):
            inicio = progresso.ler(exercicio["id"]).get("dicas_inicio")
            return dicas.estado(exercicio["dicas"], inicio, relogio())

        def do_GET(self):
            if not self.confiavel():
                return self.responder(403, {"erro": "pedido recusado"})
            url = urlparse(self.path)
            if url.path in ARQUIVOS:
                nome, tipo = ARQUIVOS[url.path]
                return self.responder(200, (WEB / nome).read_bytes(), tipo)
            if url.path == "/api/curso":
                return self.responder(200, curso(progresso))
            if url.path == "/api/dicas":
                exercicio = por_id(parse_qs(url.query).get("id", [""])[0])
                if exercicio:
                    return self.responder(200, self.estado_dicas(exercicio))
            if url.path == "/api/solucao":
                exercicio = por_id(parse_qs(url.query).get("id", [""])[0])
                if exercicio:
                    estado = self.estado_dicas(exercicio)
                    if len(estado["liberadas"]) < estado["total"]:
                        return self.responder(403, {"erro": "veja todas as dicas primeiro"})
                    return self.responder(200, {"codigo": exercicio["solucao"],
                                                "explicacao": EXPLICACOES[exercicio["id"]]})
            self.responder(404, {"erro": "não encontrado"})

        def do_POST(self):
            tipo = (self.headers.get("Content-Type") or "").split(";")[0]
            if not self.confiavel() or tipo != "application/json":
                return self.responder(403, {"erro": "pedido recusado"})
            try:
                tamanho = int(self.headers.get("Content-Length", 0))
                if not 0 < tamanho <= MAXIMO:
                    return self.responder(413, {"erro": "código grande demais"})
                dados = json.loads(self.rfile.read(tamanho))
                exercicio = por_id(dados["id"])
                codigo = dados.get("codigo", "")
                if exercicio is None or not isinstance(codigo, str):
                    raise ValueError
            except (ValueError, KeyError, TypeError):
                return self.responder(400, {"erro": "pedido inválido"})
            if self.path == "/api/enviar":
                resultado = corretor.corrigir(exercicio, codigo)
                progresso.registrar_envio(exercicio["id"], resultado["nivel"], codigo)
                resultado["status"] = progresso.ler(exercicio["id"])["status"]
                return self.responder(200, resultado)
            if self.path == "/api/avaliar":
                try:
                    avaliacoes.registrar(exercicio["id"], dados.get("opcoes", []), dados.get("comentario", ""),
                                         time.strftime("%Y-%m-%d %H:%M", time.localtime(relogio())))
                except ValueError as erro:
                    return self.responder(400, {"erro": str(erro)})
                return self.responder(200, {"ok": True})
            if self.path == "/api/dicas/iniciar":
                progresso.iniciar_dicas(exercicio["id"], relogio())
                return self.responder(200, self.estado_dicas(exercicio))
            if self.path == "/api/dicas/adiantar":
                agora = relogio()
                progresso.adiantar_dicas(exercicio["id"],
                                         lambda inicio: dicas.adiantar(exercicio["dicas"], inicio, agora))
                return self.responder(200, self.estado_dicas(exercicio))
            self.responder(404, {"erro": "não encontrado"})

    return ThreadingHTTPServer(("127.0.0.1", porta), Pedido)
