"""Nível difícil: o que mais aparece no dia a dia de um AI Engineer."""
from ._base import ex, igual

_INICIAL_GATHER = '''import asyncio

PRECOS = {"Alfa": 95, "Beta": 79, "Gama": 88}

async def consultar_preco(loja):
    await asyncio.sleep(0.2)
    return PRECOS.get(loja, 100)

async def melhor_oferta(lojas):
'''

LICOES = [
ex("dif-geradores", "Geradores com yield", "médio",
"def pedacos(texto, tamanho, sobreposicao=0):\n    pass\n",
'''def pedacos(texto, tamanho, sobreposicao=0):
    passo = tamanho - sobreposicao
    for inicio in range(0, len(texto), passo):
        yield texto[inicio:inicio + tamanho]''',
["Primeiro descubra de quanto em quanto os pedaços começam: `passo = tamanho - sobreposicao`.",
 "Gere os começos com range e três valores: início 0, fim `len(texto)` e o passo.",
 "Cada pedaço é a fatia `texto[inicio:inicio + tamanho]`. Repare que ela usa o tamanho, e não o passo.",
 "Entregue cada fatia com `yield`, dentro do for."],
testes=[igual("sem sobreposição", "list(pedacos('abcdef', 4))", ["abcd", "ef"]),
        igual("com sobreposição", "list(pedacos('abcdef', 4, 2))", ["abcd", "cdef", "ef"]),
        igual("texto vazio", "list(pedacos('', 3))", []),
        ("é um gerador", "import inspect\nassert inspect.isgenerator(pedacos('a', 1)), 'precisa usar yield'")],
nome="def pedacos"),

ex("dif-async", "async e await", "difícil",
"import asyncio\n\n# crie perguntar_ia e atender\n",
'''import asyncio

async def perguntar_ia(pergunta):
    await asyncio.sleep(0.01)
    return f"Resposta para: {pergunta}"

async def atender(paciente, pergunta):
    resposta = await perguntar_ia(pergunta)
    return f"{paciente}: {resposta}"''',
["As duas funções começam com `async def`. Comece por `async def perguntar_ia(pergunta):`.",
 "Nela, espere com `await asyncio.sleep(0.01)` e depois devolva a f-string `f\"Resposta para: {pergunta}\"`.",
 "Em `atender(paciente, pergunta)`, chame a outra função com await e guarde: `resposta = await perguntar_ia(pergunta)`.",
 "Devolva o nome, dois-pontos, um espaço e a resposta: `f\"{paciente}: {resposta}\"`."],
testes=[("as duas são assíncronas", "import inspect\nassert inspect.iscoroutinefunction(perguntar_ia) and inspect.iscoroutinefunction(atender), 'use async def nas duas'"),
        igual("perguntar_ia responde", "__import__('asyncio').run(perguntar_ia('Abre hoje?'))", "Resposta para: Abre hoje?"),
        igual("atender junta o nome", "__import__('asyncio').run(atender('Rosa', 'Abre hoje?'))", "Rosa: Resposta para: Abre hoje?"),
        igual("outro paciente", "__import__('asyncio').run(atender('Davi', 'Tem vaga?'))", "Davi: Resposta para: Tem vaga?")],
requer=[("await", None, "Use await para esperar."), ("chama", "sleep", "Simule a demora com asyncio.sleep.")],
nome="def perguntar_ia"),

ex("dif-gather", "Várias tarefas ao mesmo tempo", "difícil",
_INICIAL_GATHER + "    pass\n",
_INICIAL_GATHER + '''    tarefas = [consultar_preco(loja) for loja in lojas]
    precos = await asyncio.gather(*tarefas)
    ofertas = zip(lojas, precos)
    return min(ofertas, key=lambda oferta: oferta[1])''',
["Prepare uma tarefa por loja, sem await: `tarefas = [consultar_preco(loja) for loja in lojas]`.",
 "Rode todas juntas: `precos = await asyncio.gather(*tarefas)`. O asterisco abre a lista.",
 "Os preços voltam na mesma ordem das lojas. Junte os dois em pares com `zip(lojas, precos)`.",
 "Ache o par com o menor preço: `min(pares, key=lambda par: par[1])` e devolva."],
testes=[igual("acha a loja mais barata", "tuple(__import__('asyncio').run(melhor_oferta(['Alfa', 'Beta', 'Gama'])))", ("Beta", 79)),
        igual("uma loja só", "tuple(__import__('asyncio').run(melhor_oferta(['Gama'])))", ("Gama", 88)),
        ("consulta todas ao mesmo tempo", "import asyncio, time\ni = time.perf_counter()\nr = asyncio.run(melhor_oferta(['Alfa', 'Beta', 'Gama', 'L4', 'L5', 'L6', 'L7', 'L8']))\nassert r and time.perf_counter() - i < 1, 'demorou demais: as consultas estão em fila'")],
requer=[("chama", "gather", "Use asyncio.gather.")], nome="def melhor_oferta"),

ex("dif-fastapi", "API REST com FastAPI", "médio",
"# crie sua API aqui\n",
'''from fastapi import FastAPI

app = FastAPI()
pedidos = {}

@app.get("/saude")
def saude():
    return {"status": "ok"}

@app.get("/pedidos/{pedido_id}")
def ver_pedido(pedido_id: int):
    return {"pedido": pedidos.get(pedido_id)}

@app.post("/pedidos")
def criar_pedido(dados: dict):
    pedido_id = len(pedidos) + 1
    pedidos[pedido_id] = dados
    return {"id": pedido_id}''',
["Importe e crie a aplicação: `from fastapi import FastAPI` e `app = FastAPI()`.",
 "Para a rota de saúde, escreva `@app.get(\"/saude\")` e, na linha de baixo, uma função que devolve {\"status\": \"ok\"}.",
 "No acompanhamento, o número varia. O caminho é `\"/pedidos/{pedido_id}\"`, e a função recebe `pedido_id: int`.",
 "Para enviar um pedido, use `@app.post(\"/pedidos\")` com uma função que recebe `dados: dict`."],
tipo="analise",
requer=[("chama", "FastAPI", "Crie o app com FastAPI()"),
        ("rota", ("get", "/saude"), "Crie a rota GET /saude"),
        ("devolve", {"status": "ok"}, "Devolva {'status': 'ok'}"),
        ("rota", ("get", "/pedidos/{pedido_id}"), "Crie a rota GET /pedidos/{pedido_id}"),
        ("recebe", "pedido_id", "A função de acompanhamento deve receber pedido_id"),
        ("rota", ("post", "/pedidos"), "Crie a rota POST /pedidos")],
nome="app"),

ex("dif-pydantic", "Validando dados com Pydantic", "difícil",
"from fastapi import FastAPI\nfrom pydantic import BaseModel\n\napp = FastAPI()\n",
'''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Pergunta(BaseModel):
    cliente_id: int
    texto: str

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    return {"cliente": pergunta.cliente_id, "resposta": f"Você perguntou: {pergunta.texto}"}''',
["Crie uma classe que herda de BaseModel: `class Pergunta(BaseModel):`.",
 "Dentro dela, um campo por linha, com o tipo: `cliente_id: int` e `texto: str`. Sem valor padrão, eles são obrigatórios.",
 "Crie a rota com `@app.post(\"/perguntar\")` logo acima da função.",
 "A função recebe um parâmetro do tipo do modelo: `def perguntar(pergunta: Pergunta):`. Devolva um dicionário."],
tipo="analise",
requer=[("modelo", ("Pergunta", "cliente_id", "int"), "Crie Pergunta(BaseModel) com cliente_id: int"),
        ("modelo", ("Pergunta", "texto", "str"), "Coloque em Pergunta o campo texto: str"),
        ("rota", ("post", "/perguntar"), "Crie a rota POST /perguntar"),
        ("parametro", "Pergunta", "A função da rota deve receber um parâmetro do tipo Pergunta")],
nome="Pergunta"),

ex("dif-docker", "Docker: empacotando sua aplicação", "médio",
"# Dockerfile\n",
"FROM python:3.13-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install --no-cache-dir -r requirements.txt\nCOPY . .\nCMD [\"uvicorn\", \"main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
["Comece com `FROM python:3.13-slim` e, na linha seguinte, `WORKDIR /app`.",
 "Copie só a lista de bibliotecas: `COPY requirements.txt .`. O ponto é a pasta atual dentro da imagem.",
 "Instale com `RUN pip install -r requirements.txt` e depois copie o restante com `COPY . .`.",
 "O CMD é uma lista com cada palavra entre aspas: [\"uvicorn\", \"main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]."],
tipo="texto",
checagens=[("Usa uma imagem Python", r"^\s*FROM\s+python", "A primeira instrução é FROM python:..."),
           ("Define a pasta /app", r"^\s*WORKDIR\s+/app", "Defina a pasta com WORKDIR."),
           ("Copia requirements.txt antes do resto", r"^\s*COPY\s+requirements\.txt[\s\S]*^\s*COPY\s+\.\s+\.", "Copie o requirements.txt antes de copiar o restante."),
           ("Instala as bibliotecas", r"^\s*RUN\s+pip3? install.*-r\s+requirements\.txt", "Instale com RUN pip install -r ..."),
           ("Copia o projeto", r"^\s*COPY\s+\.\s+\.", "Copie o restante do projeto com COPY e dois pontos."),
           ("Inicia com uvicorn", r"^\s*CMD.*uvicorn", "Termine com CMD chamando o uvicorn."),
           ("Aceita pedidos de fora", r"^\s*CMD.*0\.0\.0\.0", "No CMD, use --host com 0.0.0.0.")]),
]
