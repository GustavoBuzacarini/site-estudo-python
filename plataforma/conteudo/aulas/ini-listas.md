Um sensor mede a temperatura a cada hora. Criar `temperatura1`, `temperatura2`, `temperatura3` não funciona quando são centenas de medidas. Uma **lista** guarda todos os valores em uma única variável, em ordem.

## Criando e acessando
```python
frutas = ["maçã", "uva", "manga"]
print(frutas[0])
print(frutas[2])
print(frutas[-1])
```
```saida
maçã
manga
manga
```
Cada item tem uma posição, chamada **índice**, e a contagem **começa em 0**:

| Item | maçã | uva | manga |
|---|---|---|---|
| Índice | `0` | `1` | `2` |
| De trás para frente | `-3` | `-2` | `-1` |

O índice `-1` é sempre o último item, seja qual for o tamanho da lista.

## Mudando a lista
```python
tarefas = ["estudar", "treinar"]
tarefas.append("ler")
tarefas[1] = "correr"
tarefas.remove("estudar")
print(tarefas)
```
```saida
['correr', 'ler']
```
- `append` coloca no final.
- `lista[1] = ...` troca o item daquela posição.
- `remove` tira o primeiro item igual ao informado.

O ponto em `tarefas.append` indica uma ação que pertence à lista. Chamamos isso de **método**.

## Funções prontas
```python
notas = [7, 10, 4]
print(len(notas))
print(sum(notas))
print(min(notas), max(notas))
print(sorted(notas))
```
```saida
3
21
4 10
[4, 7, 10]
```
- `len` conta quantos itens existem.
- `sum` soma todos.
- `min` e `max` dão o menor e o maior.
- `sorted` devolve uma nova lista em ordem.

A **média** é a soma dividida pela quantidade: `sum(notas) / len(notas)`.

## Pegando um pedaço
`lista[início:fim]` pega uma fatia. O fim não entra, como no `range`.
```python
dias = ["seg", "ter", "qua", "qui", "sex"]
print(dias[1:3])
print(dias[:2])
```
```saida
['ter', 'qua']
['seg', 'ter']
```
## Percorrendo e testando
```python
convidados = ["Ana", "Bia"]
print("Ana" in convidados)
for pessoa in convidados:
    print("Convite para", pessoa)
```
```saida
True
Convite para Ana
Convite para Bia
```
## Devolvendo vários resultados
Uma função pode devolver mais de um valor, separados por vírgula. O conjunto se chama **tupla**: parece uma lista, mas usa parênteses e não pode ser alterado.
```python
def extremos(numeros):
    return min(numeros), max(numeros)

print(extremos([3, 9, 1]))
```
```saida
(1, 9)
```
## Erros comuns
```erro
frutas[3]                 # só existem 0, 1 e 2: IndexError
sum([]) / len([])         # lista vazia: ZeroDivisionError
frutas = frutas.append(x) # append devolve None e você perde a lista
```
## Resumo
- Índices começam em 0, e `-1` é o último.
- `append` adiciona, `len` conta e `sum` soma.
- Média: `sum(lista) / len(lista)`.
=== EXEMPLO ===
**O problema:** uma professora quer um resumo rápido da turma: a maior nota, a média e quantos alunos ficaram abaixo de 6 e precisam de reforço.

## Como pensar
1. Maior nota: `max` já resolve.
2. Média: soma dividida pela quantidade, arredondada com `round` para 1 casa.
3. Quantos ficaram abaixo de 6: não há função pronta. Uso `for` com `if` e um contador.
4. São três respostas, então devolvo as três separadas por vírgula.

## O código
```python
def resumo_turma(notas):
    reforco = 0
    for nota in notas:
        if nota < 6:
            reforco += 1
    media = round(sum(notas) / len(notas), 1)
    return max(notas), media, reforco

print(resumo_turma([8, 5, 10, 4, 7]))
```
```saida
(10, 6.8, 2)
```
=== EXERCICIO ===
Um posto de saúde guarda vacinas em uma geladeira que precisa ficar **entre 2 e 8 graus** (o 2 e o 8 são aceitos). Fora disso, as vacinas estragam. Um sensor anota a temperatura de hora em hora, mas ninguém tem tempo de analisar os números.

## O que fazer
Complete `relatorio(temperaturas)`, que recebe uma lista com pelo menos uma medida e devolve, nesta ordem:

1. A **menor** temperatura.
2. A **maior** temperatura.
3. A **média**, arredondada para 1 casa decimal.
4. **Quantas medidas** ficaram fora da faixa.

```texto
relatorio([4, 5, 9, 1, 6])  → (1, 9, 5.0, 2)
```
Nesse exemplo, 9 e 1 estão fora da faixa, então o último valor é 2.
