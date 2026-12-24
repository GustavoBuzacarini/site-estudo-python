Um arquivo de registros tem 20 GB e o seu computador tem 8 GB de memória. Carregar tudo em uma lista trava a máquina. Mas você não precisa de tudo ao mesmo tempo: precisa de **uma linha por vez**. Os **geradores** fazem isso.

## Lista contra gerador
Pense em assistir a um filme. Uma lista é baixar o filme inteiro antes de começar. Um gerador é o streaming: chega um pedaço de cada vez, conforme você assiste.

## yield: entregar e pausar
Uma função com `yield` no lugar de `return` é um gerador.
```python
def contagem():
    print("preparando o 1")
    yield 1
    print("preparando o 2")
    yield 2

for numero in contagem():
    print("recebi", numero)
```
```saida
preparando o 1
recebi 1
preparando o 2
recebi 2
```
Observe a ordem. A função **não rodou inteira**. A cada `yield`, ela entrega um valor e **pausa** naquele ponto. Quando o `for` pede o próximo, ela continua de onde parou.

| `return` | `yield` |
|---|---|
| devolve e encerra a função | entrega e pausa a função |
| um resultado | vários resultados, um por vez |

## O gerador é preguiçoso
Chamar a função não executa nada. Só cria o gerador.
```python
def pares(limite):
    for n in range(0, limite, 2):
        yield n

gerador = pares(7)
print(next(gerador))
print(next(gerador))
print(list(gerador))
```
```saida
0
2
[4, 6]
```
- `next` pede um valor.
- `list` pede todos os que faltam e monta uma lista.
- Depois de percorrido, o gerador acaba. Para repetir, crie outro.

## Fatiando um texto em blocos
`range` com passo dá o começo de cada bloco, e a fatia pega o pedaço.
```python
texto = "abcdefg"
for i in range(0, len(texto), 3):
    print(i, texto[i:i + 3])
```
```saida
0 abc
3 def
6 g
```
O último bloco pode ser menor, e a fatia não dá erro quando passa do fim.

## Por que isso importa em IA
Para uma IA responder com base em documentos, uma técnica chamada **RAG**, primeiro cortamos os textos em pedaços, os *chunks*. O modelo recebe só os pedaços que interessam para a pergunta.

Há um cuidado: se o corte cair no meio de uma ideia, ela se perde. Por isso os pedaços costumam ter **sobreposição**, ou seja, o começo de um repete o final do anterior.
```texto
tamanho 4, sem sobreposição:      abcd | efgh
tamanho 4, com sobreposição de 2: abcd | cdef | efgh | gh
```
Na segunda linha, cada pedaço começa **2 letras** depois do anterior, porque `4 - 2` é 2. Esse é o passo do `range`.

## Erros comuns
- Usar `len()` ou `[0]` em um gerador. Ele não guarda os valores. Transforme em lista antes.
- Percorrer o mesmo gerador duas vezes. Na segunda, ele está vazio.
- Usar `return` dentro do `for`, o que encerra tudo no primeiro item.

## Resumo
- `yield` entrega um valor e pausa.
- Geradores economizam memória, pois produzem um item por vez.
- `list(gerador)` mostra tudo, e é útil para testar.
=== EXEMPLO ===
**O problema:** uma escola precisa enviar um aviso a 7 mil famílias, mas o serviço de mensagens aceita no máximo 100 contatos por vez. É preciso dividir a lista em lotes.

## Como pensar
1. São vários resultados, um lote de cada vez. Enquanto um é enviado, o próximo não precisa existir ainda: gerador.
2. Onde começa cada lote? Em 0, 100, 200... É um `range` com passo igual ao tamanho do lote.
3. Cada lote é uma fatia: do início até início mais tamanho.
4. Entrego com `yield`, para a função continuar depois.

Para testar, uso números pequenos: 5 contatos em lotes de 2.

## O código
```python
def lotes(contatos, tamanho):
    for inicio in range(0, len(contatos), tamanho):
        yield contatos[inicio:inicio + tamanho]

for lote in lotes(["a", "b", "c", "d", "e"], 2):
    print("Enviando", lote)
```
```saida
Enviando ['a', 'b']
Enviando ['c', 'd']
Enviando ['e']
```
=== EXERCICIO ===
Um escritório de advocacia quer uma IA que responda perguntas sobre contratos de 300 páginas. O contrato inteiro não cabe na pergunta, então ele precisa ser cortado em pedaços. Na primeira tentativa, cláusulas importantes foram **cortadas ao meio** e a IA respondeu errado. A solução é usar sobreposição.

## O que fazer
Complete o gerador `pedacos(texto, tamanho, sobreposicao=0)`, usando `yield`:

- cada pedaço tem até `tamanho` caracteres;
- cada pedaço começa `tamanho - sobreposicao` caracteres depois do anterior;
- continue até o início do pedaço passar do fim do texto. O último pode ser menor.

```texto
list(pedacos("abcdef", 4))     → ["abcd", "ef"]
list(pedacos("abcdef", 4, 2))  → ["abcd", "cdef", "ef"]
```
