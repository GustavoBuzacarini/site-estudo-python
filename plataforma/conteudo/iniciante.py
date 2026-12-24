"""Nível iniciante: exercícios. O texto das lições está em aulas/."""
from ._base import ex, igual


def _linha(n, texto):
    return (f"Linha {n}: {texto}",
            f"linhas = [l.rstrip() for l in SAIDA.splitlines()]\n"
            f"obtido = linhas[{n - 1}] if len(linhas) >= {n} else 'nada'\n"
            f"assert obtido == {texto!r}, f'sua linha {n} foi: {{obtido}}'")


def _variavel(nome, esperado):
    return igual(f"{nome} está certo", nome, esperado)


LICOES = [
ex("ini-print", "Mostrando mensagens com print", "fácil",
"# Escreva o recibo aqui\n",
'''print("PADARIA DO BAIRRO")
print("-" * 20)
print("Pão francês: R$", 8)
print("Café: R$", 5)
print("Total: R$", 8 + 5)''',
["São cinco linhas, então você vai usar cinco vezes o comando print. Comece pelo nome da padaria, entre aspas.",
 "Para os tracinhos, multiplique o texto por 20: `print(\"-\" * 20)`.",
 "Nos produtos, você pode separar o texto e o número com vírgula: `print(\"Café: R$\", 5)`. O espaço aparece sozinho.",
 "No total, faça a conta fora das aspas: `print(\"Total: R$\", 8 + 5)`. Confira acentos e maiúsculas."],
testes=[_linha(1, "PADARIA DO BAIRRO"), _linha(2, "-" * 20), _linha(3, "Pão francês: R$ 8"),
        _linha(4, "Café: R$ 5"), _linha(5, "Total: R$ 13"),
        ("O recibo tem só 5 linhas", "n = len(SAIDA.splitlines())\nassert n == 5, f'saíram {n} linhas'")],
nome="print"),

ex("ini-variaveis", "Variáveis e f-strings", "fácil",
"# Guarde os dados do pedido e monte a mensagem\n",
'''cliente = "Marina"
pedido = 482
minutos = 35
mensagem = f"Olá, {cliente}! Seu pedido {pedido} chega em {minutos} minutos."
print(mensagem)''',
["Comece com três variáveis, uma por linha: cliente, pedido e minutos.",
 "Marina é um texto, então vai entre aspas. 482 e 35 são números, então ficam sem aspas.",
 "A frase vai em `mensagem` e começa com a letra f antes das aspas: `mensagem = f\"Olá, ...\"`.",
 "Dentro da frase, troque cada dado pela variável entre chaves: {cliente}, {pedido} e {minutos}. Não esqueça a exclamação e o ponto final."],
testes=[_variavel("cliente", "Marina"), _variavel("pedido", 482), _variavel("minutos", 35),
        _variavel("mensagem", "Olá, Marina! Seu pedido 482 chega em 35 minutos.")],
requer=[("fstring", None, "Monte a mensagem usando uma f-string, com as variáveis entre chaves.")], nome="mensagem"),

ex("ini-operadores", "Contas e operadores", "fácil",
"convidados = 137\n\n# Calcule salgados, caixas, avulsos, custo e por_convidado\n",
'''convidados = 137

salgados = convidados * 8
caixas = salgados // 12
avulsos = salgados % 12
custo = caixas * 30 + avulsos * 3
por_convidado = round(custo / convidados, 2)

print("Caixas:", caixas, "Avulsos:", avulsos)
print("Custo total:", custo)
print("Por convidado:", por_convidado)''',
["Cada convidado come 8 salgados. Que operador dá o total? Guarde o resultado em `salgados`.",
 "Caixas cheias é uma pergunta de grupos completos: use `//` com 12. O que sobra é o resto: use `%` com 12.",
 "O custo tem duas partes: caixas vezes 30, mais avulsos vezes 3.",
 "Para o valor por convidado, divida com `/` e arredonde: `round(custo / convidados, 2)`."],
testes=[_variavel("salgados", 1096), _variavel("caixas", 91), _variavel("avulsos", 4),
        _variavel("custo", 2742), _variavel("por_convidado", 20.01)],
requer=[("operador", "FloorDiv", "Use `//` para descobrir quantas caixas cheias cabem."),
        ("operador", "Mod", "Use `%` para descobrir quantos salgados sobram.")], nome="salgados"),

ex("ini-funcoes", "Funções: reaproveitando cálculos", "médio",
"# Crie a função preco_final\n",
'''def preco_final(preco, desconto=0, frete=15):
    valor_desconto = preco * desconto / 100
    return preco - valor_desconto + frete''',
["A primeira linha é `def preco_final(preco, desconto=0, frete=15):`. Repare nos dois-pontos no final.",
 "Dentro da função, com 4 espaços, calcule quanto vale o desconto: preço vezes desconto, dividido por 100.",
 "O preço final é o preço, menos o valor do desconto, mais o frete.",
 "Entregue o resultado com `return`, e não com `print`."],
testes=[igual("só o preço", "preco_final(200)", 215), igual("com 10% de desconto", "preco_final(200, 10)", 195),
        igual("com desconto e frete grátis", "preco_final(200, 10, 0)", 180),
        igual("o desconto não vale para o frete", "preco_final(80, 100, 20)", 20)],
nome="def preco_final"),

ex("ini-if", "Decisões com if, elif e else", "médio",
"def calcular_frete(valor, distancia):\n    pass\n",
'''def calcular_frete(valor, distancia):
    if valor >= 200:
        return 0
    elif distancia <= 5:
        return 8
    elif distancia <= 15:
        return 15
    else:
        return 25''',
["Qual regra vence todas as outras? O frete grátis. Então ela é testada primeiro.",
 "\"A partir de 200\" inclui o próprio 200: `if valor >= 200:` e, dentro, `return 0`.",
 "Depois use `elif` para as distâncias, da menor para a maior: até 5 km e até 15 km. \"Até\" inclui o número: `<=`.",
 "O que sobrou é mais de 15 km: use `else` e devolva 25."],
testes=[igual("pedido de 250 é grátis", "calcular_frete(250, 30)", 0),
        igual("exatamente 200 também é grátis", "calcular_frete(200, 10)", 0),
        igual("199 ainda paga", "calcular_frete(199, 3)", 8), igual("exatamente 5 km", "calcular_frete(80, 5)", 8),
        igual("exatamente 15 km", "calcular_frete(80, 15)", 15), igual("20 km", "calcular_frete(80, 20)", 25)],
requer=[("if", None, "Use if, elif e else.")], nome="def calcular_frete"),

ex("ini-for", "Repetindo com for", "médio",
"def calcular_comissao(vendas):\n    pass\n",
'''def calcular_comissao(vendas):
    total = 0
    for venda in vendas:
        if venda >= 100:
            total += venda * 5 / 100
    return total''',
["Você precisa de um total que cresce. Crie `total = 0` antes do laço.",
 "Passe por cada venda da lista: `for venda in vendas:`.",
 "Dentro do for, use um if para considerar só as vendas de 100 ou mais.",
 "Dentro do if, some a comissão: `total += venda * 5 / 100`. O `return total` fica fora do for, alinhado com ele."],
testes=[igual("mistura de vendas", "round(calcular_comissao([300, 50, 100]), 2)", 20.0),
        igual("99 não conta", "round(calcular_comissao([99, 200]), 2)", 10.0),
        igual("nenhuma venda alcança 100", "calcular_comissao([20, 30])", 0),
        igual("mês sem vendas", "calcular_comissao([])", 0)],
requer=[("for", None, "Resolva usando um laço for.")], nome="def calcular_comissao"),

ex("ini-while", "Repetindo com while", "médio",
"def meses_para_meta(meta, deposito):\n    pass\n",
'''def meses_para_meta(meta, deposito):
    saldo = 0
    meses = 0
    while saldo < meta:
        saldo += deposito
        saldo *= 1.01
        meses += 1
    return meses''',
["Prepare duas variáveis antes do laço: o saldo e a contagem de meses, ambas começando em 0.",
 "Continue enquanto o saldo ainda não chegou à meta: `while saldo < meta:`.",
 "Em cada volta passa um mês. Primeiro some o depósito ao saldo, depois multiplique o saldo por 1.01.",
 "Ainda dentro do laço, some 1 aos meses. Fora do laço, devolva os meses com `return`."],
testes=[igual("meta de 1000", "meses_para_meta(1000, 100)", 10), igual("meta de 500", "meses_para_meta(500, 100)", 5),
        igual("meta alcançada no 1º mês", "meses_para_meta(100, 100)", 1),
        igual("o rendimento conta", "meses_para_meta(5000, 200)", 23),
        igual("meta zero", "meses_para_meta(0, 100)", 0)],
requer=[("while", None, "Resolva usando um laço while.")], nome="def meses_para_meta"),

ex("ini-listas", "Listas", "médio",
"def relatorio(temperaturas):\n    pass\n",
'''def relatorio(temperaturas):
    fora = 0
    for t in temperaturas:
        if t < 2 or t > 8:
            fora += 1
    media = round(sum(temperaturas) / len(temperaturas), 1)
    return min(temperaturas), max(temperaturas), media, fora''',
["Três das quatro respostas saem de funções prontas: min, max e, para a média, sum dividido por len.",
 "A média precisa de 1 casa decimal: `round(sum(temperaturas) / len(temperaturas), 1)`.",
 "Para contar as medidas fora da faixa, crie um contador em 0 e use um for com if. Fora da faixa é menor que 2 **ou** maior que 8.",
 "Devolva os quatro valores na ordem pedida, separados por vírgula: `return menor, maior, media, fora`."],
testes=[igual("exemplo do enunciado", "tuple(relatorio([4, 5, 9, 1, 6]))", (1, 9, 5.0, 2)),
        igual("2 e 8 são aceitos", "tuple(relatorio([2, 8]))", (2, 8, 5.0, 0)),
        igual("média arredondada", "tuple(relatorio([3, 3, 4]))", (3, 4, 3.3, 0)),
        igual("uma medida negativa", "tuple(relatorio([-1]))", (-1, -1, -1.0, 1))],
nome="def relatorio"),

ex("ini-dicionarios", "Dicionários", "médio",
"def total_por_produto(vendas):\n    pass\n",
'''def total_por_produto(vendas):
    totais = {}
    for produto, quantidade in vendas:
        totais[produto] = totais.get(produto, 0) + quantidade
    return totais''',
["A pergunta é \"quanto por produto\", então comece com um dicionário vazio: `totais = {}`.",
 "Cada venda é um par. Use duas variáveis no laço: `for produto, quantidade in vendas:`.",
 "Pegue o total atual daquele produto, ou 0 se for a primeira vez: `totais.get(produto, 0)`.",
 "Some a quantidade e guarde de volta: `totais[produto] = totais.get(produto, 0) + quantidade`. No final, devolva totais."],
testes=[igual("soma o produto repetido", "total_por_produto([('café', 2), ('pão', 5), ('café', 1)])", {"café": 3, "pão": 5}),
        igual("um produto só", "total_por_produto([('bolo', 4)])", {"bolo": 4}),
        igual("dia sem vendas", "total_por_produto([])", {})],
nome="def total_por_produto"),

ex("ini-strings", "Trabalhando com textos", "médio",
"def limpar_emails(texto):\n    pass\n",
'''def limpar_emails(texto):
    emails = []
    for item in texto.split(";"):
        email = item.strip().lower()
        if "@" in email:
            emails.append(email)
    return emails''',
["Os e-mails estão em um texto só. Separe com `texto.split(\";\")`, que devolve uma lista.",
 "Crie uma lista vazia para o resultado e percorra os itens com for.",
 "Limpe cada item: `item.strip().lower()`. Guarde o resultado em uma variável.",
 "Só adicione com append se houver arroba: `if \"@\" in email:`. Isso também elimina os itens vazios. No final, devolva a lista."],
testes=[igual("exemplo do enunciado", "limpar_emails(' Ana@Site.com ;bia@site.com; 99999-0000;')", ["ana@site.com", "bia@site.com"]),
        igual("mantém a ordem", "limpar_emails('Z@x.com;A@x.com')", ["z@x.com", "a@x.com"]),
        igual("nenhum e-mail válido", "limpar_emails('caio; 1234')", []), igual("texto vazio", "limpar_emails('')", [])],
nome="def limpar_emails"),
]
