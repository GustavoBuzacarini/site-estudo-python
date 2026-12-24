"""Nível intermediário: exercícios. O texto das lições está em aulas/."""
from ._base import ex, igual

_RODAR = """
def rodar(funcao):
    ambiente = dict(globals())
    ambiente['frete_gratis'] = funcao
    nomes = [n for n in ambiente if n.startswith('test_') and callable(ambiente[n])]
    if not nomes:
        raise LookupError('crie pelo menos uma função que comece com test_')
    for n in nomes:
        type(ambiente[n])(ambiente[n].__code__, ambiente)()
"""


def _defeito(nome, funcao, falta):
    return (nome, _RODAR + f"""
try:
    rodar({funcao})
except AssertionError:
    pass
else:
    raise AssertionError({falta!r})""")


_PRODUTOS = ("[{'nome': 'copo', 'preco': 10, 'estoque': 5}, {'nome': 'mesa', 'preco': 300, 'estoque': 2}, "
             "{'nome': 'prato', 'preco': 20, 'estoque': 0}, {'nome': 'vaso', 'preco': 49, 'estoque': 1}, "
             "{'nome': 'pano', 'preco': 50, 'estoque': 9}]")

LICOES = [
ex("int-comprehension", "List comprehension", "fácil",
"def ofertas(produtos):\n    pass\n",
'''def ofertas(produtos):
    return [p["nome"].upper() for p in produtos if p["preco"] < 50 and p["estoque"] >= 1]''',
["Você vai criar uma lista a partir de outra. O molde é `[resultado for p in produtos if condição]`.",
 "Cada `p` é um dicionário. O nome em maiúsculas é `p[\"nome\"].upper()`.",
 "São duas condições ao mesmo tempo, então junte com `and`: preço menor que 50 e estoque de pelo menos 1.",
 "Coloque tudo em uma linha, com `return` antes do colchete."],
testes=[igual("filtra por preço e estoque", f"ofertas({_PRODUTOS})", ["COPO", "VASO"]),
        igual("lista vazia", "ofertas([])", []),
        igual("tudo esgotado", "ofertas([{'nome': 'copo', 'preco': 10, 'estoque': 0}])", [])],
requer=[("comprehension", None, "Use uma list comprehension.")], nome="def ofertas"),

ex("int-excecoes", "Tratando erros com try/except", "médio",
"def somar_gastos(celulas):\n    pass\n",
'''def somar_gastos(celulas):
    total = 0
    ignoradas = 0
    for celula in celulas:
        try:
            total += float(celula)
        except ValueError:
            ignoradas += 1
    return total, ignoradas''',
["Você precisa de dois acumuladores começando em 0: o total e a quantidade de células ignoradas.",
 "Percorra as células com for e coloque o try **dentro** do laço, para uma célula ruim não parar as outras.",
 "No try, tente converter e somar: `total += float(celula)`.",
 "No `except ValueError:`, some 1 às ignoradas. Depois do laço, devolva os dois: `return total, ignoradas`."],
testes=[igual("exemplo do enunciado", "tuple(somar_gastos(['10', 'a confirmar', '5.5', '']))", (15.5, 2)),
        igual("tudo certo", "tuple(somar_gastos(['1', '2']))", (3, 0)),
        igual("erro no começo não para o resto", "tuple(somar_gastos(['?', '7']))", (7, 1)),
        igual("planilha vazia", "tuple(somar_gastos([]))", (0, 0))],
requer=[("try", None, "Use try/except.")], nome="def somar_gastos"),

ex("int-classes", "Classes e objetos", "médio",
"class Carrinho:\n    pass\n",
'''class Carrinho:
    def __init__(self):
        self.itens = {}

    def adicionar(self, nome, preco):
        self.itens[nome] = preco

    def remover(self, nome):
        if nome not in self.itens:
            return False
        del self.itens[nome]
        return True

    def total(self):
        return sum(self.itens.values())''',
["Comece pelo `__init__(self)`, que cria o dicionário vazio: `self.itens = {}`.",
 "Em `adicionar(self, nome, preco)`, guarde o preço usando o nome como chave: `self.itens[nome] = preco`.",
 "Em `remover(self, nome)`, teste primeiro se o nome não está em self.itens e devolva False. Senão, use `del self.itens[nome]` e devolva True.",
 "Em `total(self)`, devolva `sum(self.itens.values())`. Com o carrinho vazio, a soma já dá 0."],
testes=[igual("começa vazio", "Carrinho().total()", 0),
        ("soma os preços", "c = Carrinho(); c.adicionar('livro', 40); c.adicionar('caneta', 5)\nassert c.total() == 45, f'total {c.total()}'"),
        ("remove o que existe", "c = Carrinho(); c.adicionar('livro', 40)\nassert c.remover('livro') is True, 'remover deveria devolver True'\nassert c.total() == 0, f'total {c.total()}'"),
        ("não remove o que não existe", "c = Carrinho(); c.adicionar('livro', 40)\nassert c.remover('mesa') is False, 'remover deveria devolver False'\nassert c.total() == 40, f'total {c.total()}'"),
        ("cada cliente tem o seu carrinho", "a = Carrinho(); b = Carrinho(); a.adicionar('livro', 40)\nassert b.total() == 0, 'os carrinhos estão misturados: crie o dicionário no __init__'")],
requer=[("classe", None, "Crie uma classe.")], nome="class Carrinho"),

ex("int-arquivos", "Arquivos e JSON", "médio",
"import json\n\ndef salvar_tarefas(caminho, tarefas):\n    pass\n\ndef carregar_tarefas(caminho):\n    pass\n",
'''import json

def salvar_tarefas(caminho, tarefas):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo)

def carregar_tarefas(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []''',
["Em salvar_tarefas, abra o arquivo para escrever: `with open(caminho, \"w\", encoding=\"utf-8\") as arquivo:`.",
 "Dentro do with, grave com `json.dump(tarefas, arquivo)`: primeiro os dados, depois o arquivo.",
 "Em carregar_tarefas, abra sem o \"w\" e devolva `json.load(arquivo)`.",
 "Coloque a leitura em um try. São dois erros possíveis: `except (FileNotFoundError, json.JSONDecodeError):`, devolvendo []."],
testes=[("salva e carrega", "salvar_tarefas('t.json', ['estudar', 'treinar'])\nassert carregar_tarefas('t.json') == ['estudar', 'treinar'], f\"obtido {carregar_tarefas('t.json')}\""),
        ("mantém acentos", "salvar_tarefas('a.json', ['pão', 'café'])\nassert carregar_tarefas('a.json') == ['pão', 'café'], f\"obtido {carregar_tarefas('a.json')}\""),
        igual("arquivo que não existe", "carregar_tarefas('nao_existe.json')", []),
        ("arquivo estragado", "f = open('ruim.json', 'w'); f.write('[\"estu'); f.close()\nassert carregar_tarefas('ruim.json') == [], 'deveria devolver uma lista vazia'")],
requer=[("with", None, "Abra o arquivo com with.")], nome="def salvar_tarefas"),

ex("int-tipagem", "Tipagem (type hints)", "fácil",
"def dentro_do_orcamento(custos, limite=10.0):\n    pass\n",
'''def dentro_do_orcamento(custos: list[float], limite: float = 10.0) -> bool:
    return sum(custos) <= limite''',
["Anote o primeiro parâmetro: uma lista de números decimais é `custos: list[float]`.",
 "No segundo, o tipo vem antes do valor padrão: `limite: float = 10.0`.",
 "A resposta é verdadeiro ou falso, então o retorno é `-> bool`, antes dos dois-pontos.",
 "No corpo, basta devolver a comparação: `return sum(custos) <= limite`."],
testes=[igual("cabe no orçamento", "dentro_do_orcamento([2.5, 3.0])", True), igual("passou do limite", "dentro_do_orcamento([6.0, 5.0])", False),
        igual("limite maior", "dentro_do_orcamento([6.0, 5.0], 20.0)", True),
        igual("exatamente no limite", "dentro_do_orcamento([4.0, 6.0])", True), igual("dia sem gastos", "dentro_do_orcamento([])", True)],
requer=[("anotado", "dentro_do_orcamento", "Anote o tipo dos dois parâmetros e do retorno.")], nome="def dentro_do_orcamento"),

ex("int-testes", "Escrevendo testes", "médio",
"def frete_gratis(valor):\n    return valor >= 200\n\n# escreva seus testes abaixo\n",
'''def frete_gratis(valor):
    return valor >= 200

def test_valor_alto_tem_frete_gratis():
    assert frete_gratis(350) is True

def test_valor_baixo_paga_frete():
    assert frete_gratis(50) is False

def test_limite_de_200():
    assert frete_gratis(200) is True''',
["Crie uma função sem parâmetros cujo nome comece com test_, por exemplo `def test_valor_alto():`.",
 "Dentro dela, afirme o que espera: `assert frete_gratis(350) is True`.",
 "Faça outra função para um valor baixo: `assert frete_gratis(50) is False`.",
 "Falta o limite: uma terceira função com `assert frete_gratis(200) is True`. É ela que pega a troca de `>=` por `>`."],
testes=[("seus testes passam na versão correta", _RODAR + "try:\n    rodar(lambda v: v >= 200)\nexcept AssertionError:\n    raise AssertionError('um dos seus testes falhou no código correto: confira o que ele afirma')"),
        _defeito("pegam a versão que sempre diz sim", "lambda v: True", "falta testar um valor baixo, que não tem frete grátis"),
        _defeito("pegam a versão que sempre diz não", "lambda v: False", "falta testar um valor alto, que tem frete grátis"),
        _defeito("pegam o erro no limite de 200", "lambda v: v > 200", "falta testar o valor exato de 200")],
nome="def test_"),

ex("int-decoradores", "Decoradores", "difícil",
"historico = []\n\n# crie registrar e transferir\n",
'''historico = []

def registrar(funcao):
    def embrulho(*args, **kwargs):
        historico.append(funcao.__name__)
        return funcao(*args, **kwargs)
    return embrulho

@registrar
def transferir(para, valor):
    return f"R$ {valor} enviados para {para}"''',
["O decorador recebe uma função: `def registrar(funcao):`. Dentro dele, crie outra função, `embrulho`.",
 "O embrulho precisa aceitar qualquer parâmetro: `def embrulho(*args, **kwargs):`.",
 "Dentro do embrulho, adicione `funcao.__name__` ao historico e devolva o resultado de `funcao(*args, **kwargs)`.",
 "Termine registrar com `return embrulho`, sem parênteses. Depois escreva @registrar na linha acima de `def transferir(para, valor):`."],
testes=[igual("transferir devolve a mensagem", "transferir('Ana', 50)", "R$ 50 enviados para Ana"),
        ("a chamada fica no histórico", "historico.clear(); transferir('Ana', 50); transferir('Bia', 10)\nassert historico == ['transferir', 'transferir'], f'histórico: {historico}'"),
        ("funciona com outras funções", "historico.clear()\n@registrar\ndef somar(a, b=0):\n    return a + b\nr = somar(2, b=3)\nassert r == 5, f'o resultado virou {r}'\nassert historico == ['somar'], f'histórico: {historico}'")],
requer=[("decorador", "registrar", "Aplique o decorador com @registrar.")], nome="def registrar"),

ex("int-git", "Git: salvando seu trabalho", "fácil",
"# um comando por linha\n",
"git init\ngit add .\ngit commit -m \"Primeira versão da calculadora\"\ngit switch -c tela-login",
["São quatro comandos, todos começando com git. O primeiro transforma a pasta em repositório.",
 "Para preparar todos os arquivos, use add seguido de um ponto.",
 "O commit leva -m e a mensagem entre aspas: `git commit -m \"mensagem\"`.",
 "Para criar um branch e já entrar nele, use `git switch -c` e o nome."],
tipo="texto",
checagens=[("Inicia o repositório", r"^\s*git init\b", "Comece com o comando que inicia o repositório."),
           ("Prepara todos os arquivos", r"^\s*git add (\.|-A|--all)(\s|$)", "Prepare todos os arquivos: git add seguido de um ponto."),
           ("Faz commit com mensagem", r"^\s*git commit .*-[a-z]*m\s*[\"'].+[\"']", "O commit precisa de -m e a mensagem entre aspas."),
           ("Cria e entra no branch tela-login", r"^\s*git (switch -c|checkout -b) tela-login\s*$", "Crie e entre no branch tela-login em um só comando.")]),
]
