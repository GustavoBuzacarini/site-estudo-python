Criar uma lista a partir de outra é uma das tarefas mais comuns em Python: pegar só os clientes ativos, transformar textos, extrair um campo. Você já sabe fazer isso com `for` e `append`. A **list comprehension** faz o mesmo em uma linha.

## Do for para a comprehension
Este código guarda o dobro de cada número:
```python
dobros = []
for n in [1, 2, 3]:
    dobros.append(n * 2)
print(dobros)
```
```saida
[2, 4, 6]
```
E esta é a mesma coisa com comprehension:
```python
dobros = [n * 2 for n in [1, 2, 3]]
print(dobros)
```
```saida
[2, 4, 6]
```
As mesmas peças estão ali, só que em outra ordem:

- `n * 2` é o que vai para a lista. Antes estava dentro do `append`.
- `for n in [1, 2, 3]` é o laço de sempre.
- Os colchetes dizem que o resultado é uma lista.

Leia assim: "**n vezes 2, para cada n** nesta lista".

## Filtrando com if
Coloque a condição no final. Só entram os itens em que ela é verdadeira.
```python
notas = [8, 3, 9, 5]
aprovadas = [n for n in notas if n >= 7]
print(aprovadas)
```
```saida
[8, 9]
```
## O molde completo
```texto
[ resultado  for item in lista  if condição ]
     3              1               2
```
Os números mostram a ordem em que o Python pensa: primeiro pega o item, depois confere a condição e por fim calcula o resultado.

## Com listas de dicionários
Dados vindos de um sistema ou de uma API costumam chegar assim: uma lista em que cada item é um dicionário.
```python
usuarios = [
    {"nome": "Ana", "ativo": True},
    {"nome": "Beto", "ativo": False},
]
ativos = [u["nome"] for u in usuarios if u["ativo"]]
print(ativos)
```
```saida
['Ana']
```
Aqui `u` é um dicionário inteiro a cada volta, e `u["nome"]` pega só o campo que interessa.

## Também existe para dicionários
```python
tamanhos = {p: len(p) for p in ["sol", "nuvem"]}
print(tamanhos)
```
```saida
{'sol': 3, 'nuvem': 5}
```
## Quando não usar
Comprehension é boa para **criar uma lista** de forma simples. Se houver várias condições, tratamento de erros ou muitas etapas, um `for` comum é mais fácil de ler. Código legível vale mais que código curto.

## Erros comuns
- Colocar o `if` antes do `for`. O filtro vai no final.
- Esquecer os colchetes.
- Usar comprehension só para dar `print`. Para isso, use `for`.

## Resumo
- `[resultado for item in lista if condição]`.
- O `if` é opcional e serve de filtro.
- Se ficar difícil de ler, volte para o `for`.
=== EXEMPLO ===
**O problema:** um hospital quer ligar para os pacientes que faltaram à consulta. O sistema devolve todos os pacientes do dia, e a recepção precisa só dos telefones de quem faltou.

## Como pensar
1. Entrada: uma lista de dicionários. Saída: uma lista só com telefones. Criar uma lista a partir de outra pede comprehension.
2. O que vai para a lista? `p["telefone"]`.
3. Qual é o filtro? Quem **não** compareceu: `not p["veio"]`.

## O código
```python
def telefones_faltosos(pacientes):
    return [p["telefone"] for p in pacientes if not p["veio"]]

dia = [
    {"nome": "Rui", "telefone": "1111", "veio": True},
    {"nome": "Eva", "telefone": "2222", "veio": False},
    {"nome": "Ivo", "telefone": "3333", "veio": False},
]
print(telefones_faltosos(dia))
```
```saida
['2222', '3333']
```
=== EXERCICIO ===
A loja **Casa & Cia** vai mandar uma mensagem com as ofertas da semana. O sistema devolve todos os produtos, mas na última campanha a loja anunciou itens **esgotados** e recebeu dezenas de reclamações.

Cada produto é um dicionário com `nome`, `preco` e `estoque`.

## O que fazer
Complete `ofertas(produtos)`, que devolve uma lista com os nomes **em maiúsculas** dos produtos que:

- custam **menos de 50** reais;
- têm **pelo menos 1** unidade em estoque.

Use uma list comprehension.
```texto
ofertas([
    {"nome": "copo", "preco": 10, "estoque": 5},
    {"nome": "mesa", "preco": 300, "estoque": 2},
    {"nome": "prato", "preco": 20, "estoque": 0},
])
→ ["COPO"]
```
