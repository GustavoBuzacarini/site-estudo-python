Em uma lista, você encontra um item pela posição. Mas ninguém pergunta "qual o preço do produto na posição 7?". A pergunta é "qual o preço **do café**?". Quando você quer procurar pelo nome, use um **dicionário**.

## Chave e valor
Um dicionário funciona como uma agenda de contatos: você procura pelo nome (a **chave**) e encontra o telefone (o **valor**).
```python
precos = {"café": 5, "pão": 1, "suco": 8}
print(precos["café"])
```
```saida
5
```
- As chaves `{ }` criam o dicionário.
- Cada par usa dois-pontos: `chave: valor`.
- Os pares são separados por vírgula.
- As chaves não se repetem.

## Adicionando e alterando
O comando é o mesmo para as duas coisas. Se a chave já existe, o valor é trocado. Se não existe, o par é criado.
```python
precos = {"café": 5}
precos["café"] = 6
precos["bolo"] = 12
print(precos)
```
```saida
{'café': 6, 'bolo': 12}
```
## Quando a chave pode não existir
Pedir uma chave que não existe com `[ ]` causa um `KeyError`. O método `get` evita isso: você informa o que deseja receber caso ela não exista.
```python
estoque = {"caneta": 10}
print(estoque.get("caneta", 0))
print(estoque.get("lápis", 0))
print("lápis" in estoque)
```
```saida
10
0
False
```
## Percorrendo
`.items()` entrega a chave e o valor juntos, um par por volta.
```python
idades = {"Ana": 20, "Bia": 25}
for nome, idade in idades.items():
    print(f"{nome} tem {idade} anos")
```
```saida
Ana tem 20 anos
Bia tem 25 anos
```
Repare nas **duas variáveis** no `for`. Cada par é separado nelas automaticamente. O mesmo vale para uma lista de pares:
```python
visitas = [("site", 30), ("app", 45)]
for origem, quantidade in visitas:
    print(origem, quantidade)
```
```saida
site 30
app 45
```
## O padrão de contar por grupo
Este é o uso mais importante de dicionários no dia a dia: somar ou contar **por categoria**. É o acumulador da lição de `for`, mas com um total para cada chave.
```python
votos = ["azul", "verde", "azul"]
contagem = {}
for cor in votos:
    contagem[cor] = contagem.get(cor, 0) + 1
print(contagem)
```
```saida
{'azul': 2, 'verde': 1}
```
Leia a linha principal da direita para a esquerda:

1. `contagem.get(cor, 0)`: pegue a contagem atual dessa cor, ou 0 se for a primeira vez.
2. `+ 1`: some mais um voto.
3. `contagem[cor] = ...`: guarde de volta.

## Erros comuns
```erro
precos["chá"]             # chave que não existe: KeyError
contagem[cor] += 1        # na 1ª vez a chave não existe: KeyError
{"café" = 5}              # é com dois-pontos: SyntaxError
```
## Resumo
- `d[chave]` lê, e `d[chave] = valor` cria ou altera.
- `d.get(chave, 0)` evita erro quando a chave não existe.
- Para somar por grupo: `d[chave] = d.get(chave, 0) + valor`.
=== EXEMPLO ===
**O problema:** três amigos dividem um apartamento e anotam os gastos em uma lista. No fim do mês, querem saber quanto cada um gastou para acertar as contas.

## Como pensar
1. A pergunta é "quanto **por pessoa**": um total para cada nome. Isso pede um dicionário.
2. Começo com o dicionário vazio, porque ainda não somei nada.
3. Cada anotação tem duas partes, nome e valor. Uso duas variáveis no `for`.
4. Somo o valor ao total daquela pessoa, usando `get` para o caso de ser a primeira vez.

## O código
```python
def gastos_por_pessoa(anotacoes):
    totais = {}
    for nome, valor in anotacoes:
        totais[nome] = totais.get(nome, 0) + valor
    return totais

print(gastos_por_pessoa([("Leo", 50), ("Rui", 20), ("Leo", 30)]))
```
```saida
{'Leo': 80, 'Rui': 20}
```
=== EXERCICIO ===
A cafeteria **Grão Bom** joga comida fora todo dia porque compra ingredientes no chute. O caixa registra cada venda como um par `(produto, quantidade)`, mas o mesmo produto aparece várias vezes ao longo do dia.

O dono quer saber **quantas unidades de cada produto** foram vendidas, para comprar a quantidade certa.

## O que fazer
Complete `total_por_produto(vendas)`, que devolve um dicionário com o total de cada produto.
```texto
total_por_produto([("café", 2), ("pão", 5), ("café", 1)])
→ {"café": 3, "pão": 5}
```
Se não houve vendas, devolva um dicionário vazio.
