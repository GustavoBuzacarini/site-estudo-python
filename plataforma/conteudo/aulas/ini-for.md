Uma loja faz 300 vendas por dia. Somar uma por uma exigiria 300 linhas de código. Quando a mesma ação se repete para cada item de um conjunto, usamos o laço `for`.

## Lendo um for
```python
for nome in ["Ana", "Bia", "Caio"]:
    print("Olá,", nome)
```
```saida
Olá, Ana
Olá, Bia
Olá, Caio
```
Os valores entre colchetes `[ ]` formam uma **lista**, que você vai estudar em detalhes daqui a pouco. Por enquanto, basta saber que ela guarda vários valores em ordem.

Leia o código em voz alta: "**para cada** nome **nesta** lista, mostre olá". A cada volta, a variável `nome` recebe o próximo item:

1. Na 1ª volta, `nome` vale "Ana".
2. Na 2ª volta, vale "Bia".
3. Na 3ª volta, vale "Caio". A lista acabou, então o laço termina.

O que está com 4 espaços se repete. O que está fora roda uma vez só, depois do laço.

## range: repetindo por números
`range` gera uma sequência de números. **O último não entra.**
```python
for n in range(1, 4):
    print(n)
```
```saida
1
2
3
```
- `range(1, 4)` gera 1, 2 e 3.
- `range(3)` começa do zero: 0, 1 e 2.
- `range(0, 10, 5)` anda de 5 em 5: 0 e 5.

> Para ir de 1 até `n` incluindo o `n`, escreva `range(1, n + 1)`.

## O padrão do acumulador
Este é o truque que mais aparece com `for`. Você cria uma variável **antes** do laço e vai somando nela a cada volta.
```python
total = 0
for valor in [10, 20, 5]:
    total += valor
print(total)
```
```saida
35
```
Acompanhe o que acontece:

| Volta | `valor` | `total` depois da soma |
|---|---|---|
| 1 | 10 | 10 |
| 2 | 20 | 30 |
| 3 | 5 | 35 |

Montar essa tabela no papel é a melhor forma de entender um laço que não está funcionando.

## Escolhendo o que entra: for com if
Um `if` dentro do `for` filtra os itens. Repare que a indentação aumenta: são 8 espaços dentro do `if`.
```python
aprovados = 0
for nota in [8, 4, 9, 5]:
    if nota >= 7:
        aprovados += 1
print(aprovados)
```
```saida
2
```
Aqui o acumulador soma 1 por item, então ele funciona como um **contador**.

## Erros comuns
```erro
for v in vendas:
    total = 0          # zera a cada volta: crie antes do for
    total += v

def somar(vendas):
    total = 0
    for v in vendas:
        total += v
        return total   # dentro do for: para já na 1ª volta
```
O `return` deve ficar alinhado com o `for`, para rodar só depois da última volta.

## Resumo
- `for item in lista:` repete o bloco para cada item.
- `range(a, b)` vai de `a` até `b - 1`.
- Acumulador: crie antes, some dentro e use depois.
=== EXEMPLO ===
**O problema:** uma ONG recebe doações pelo site. Doações de menos de 10 reais não cobrem a taxa do banco, então a coordenação quer saber quanto entrou considerando só as de **10 reais ou mais**.

## Como pensar
1. São várias doações, e a ação se repete para cada uma: `for`.
2. Preciso de um total que cresce: acumulador começando em 0.
3. Nem toda doação conta: `if` dentro do `for`.
4. O resultado só fica pronto no final: `return` fora do `for`.

## O código
```python
def total_util(doacoes):
    total = 0
    for valor in doacoes:
        if valor >= 10:
            total += valor
    return total

print(total_util([50, 5, 10, 8, 30]))
```
```saida
90
```
Conferindo: entram 50, 10 e 30. Os valores 5 e 8 ficam de fora.
=== EXERCICIO ===
Paulo vende móveis e recebe uma comissão de **5%** sobre cada venda, mas **só nas vendas de 100 reais ou mais**. Todo fim de mês ele passa horas na calculadora e ainda desconfia do valor que a empresa paga.

## O que fazer
Complete `calcular_comissao(vendas)`, que recebe a lista de vendas do mês e devolve o total da comissão. Use um laço `for`.
```texto
calcular_comissao([300, 50, 100])  → 20.0
```
Nesse exemplo, 300 rende 15 reais, 50 não rende nada e 100 rende 5 reais.

> Para calcular 5% de um valor, faça `valor * 5 / 100`.
