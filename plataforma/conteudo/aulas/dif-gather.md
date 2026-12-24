Na lição anterior, o garçom aprendeu a não ficar parado. Agora ele vai atender várias mesas de verdade. Se você precisa de 10 respostas da internet e cada uma leva 1 segundo, uma por vez são 10 segundos. Todas juntas, cerca de 1.

## Uma por vez: ainda é lento
Usar `await` em sequência espera cada tarefa terminar antes de começar a próxima.
```python
import asyncio
import time

async def buscar(nome):
    await asyncio.sleep(0.1)
    return nome.upper()

async def em_fila():
    a = await buscar("a")
    b = await buscar("b")
    c = await buscar("c")
    return [a, b, c]

inicio = time.perf_counter()
print(asyncio.run(em_fila()))
print("Passou de 0.3 s?", time.perf_counter() - inicio >= 0.29)
```
```saida
['A', 'B', 'C']
Passou de 0.3 s? True
```
Três esperas de 0,1 somam 0,3 segundo.

## Todas juntas: asyncio.gather
`gather` significa "reunir". Ele inicia todas as corrotinas e espera até a última terminar.
```python
import asyncio
import time

async def buscar(nome):
    await asyncio.sleep(0.1)
    return nome.upper()

async def juntas():
    return await asyncio.gather(buscar("a"), buscar("b"), buscar("c"))

inicio = time.perf_counter()
print(asyncio.run(juntas()))
print("Menos de 0.25 s?", time.perf_counter() - inicio < 0.25)
```
```saida
['A', 'B', 'C']
Menos de 0.25 s? True
```
O tempo total é o da tarefa **mais demorada**, e não a soma.

> Os resultados voltam **na mesma ordem** em que você passou as tarefas, mesmo que uma termine antes da outra.

## Quando a quantidade varia: o asterisco
`gather` recebe as tarefas separadas por vírgula. Se elas estão em uma lista, o `*` **abre a lista** e entrega os itens um a um.
```python
numeros = [1, 2, 3]
print(numeros)
print(*numeros)
```
```saida
[1, 2, 3]
1 2 3
```
Aplicando ao `gather`:
```python
import asyncio

async def tamanho(texto):
    await asyncio.sleep(0.01)
    return len(texto)

async def medir(textos):
    tarefas = [tamanho(t) for t in textos]
    return await asyncio.gather(*tarefas)

print(asyncio.run(medir(["sol", "nuvem"])))
```
```saida
[3, 5]
```
Lembre que `tamanho(t)`, sem `await`, só **prepara** a tarefa. Quem faz todas andarem é o `gather`.

## Juntando resultado e origem: zip
Como a ordem é mantida, `zip` combina a lista original com a de respostas, em pares.
```python
nomes = ["Ana", "Bia"]
idades = [20, 25]
print(list(zip(nomes, idades)))
```
```saida
[('Ana', 20), ('Bia', 25)]
```
## Achando o menor par: min com key
Para encontrar o menor item segundo um critério, use `key` com uma pequena função. `lambda par: par[1]` significa "de cada par, olhe o segundo valor".
```python
pares = [("Ana", 25), ("Bia", 20)]
print(min(pares, key=lambda par: par[1]))
```
```saida
('Bia', 20)
```
## Cuidados na vida real
- Serviços limitam a quantidade de pedidos. Disparar mil de uma vez pode bloquear você.
- Se uma tarefa falhar, o `gather` levanta o erro. Com `return_exceptions=True`, ele devolve o erro no lugar do resultado e as outras seguem.

## Erros comuns
- Usar `await` dentro da comprehension: `[await buscar(n) for n in nomes]` volta a ser uma fila.
- Esquecer o `*` ao passar uma lista.
- Esquecer o `await` antes do `gather`.

## Resumo
- `await asyncio.gather(*tarefas)` roda tudo junto.
- O tempo é o da tarefa mais lenta.
- Os resultados mantêm a ordem.
=== EXEMPLO ===
**O problema:** um site de viagens mostra o clima de várias cidades. Cada consulta leva um tempo. Consultando em fila, a página demorava 8 segundos e as pessoas desistiam.

## Como pensar
1. As consultas não dependem uma da outra, então podem ser simultâneas: `gather`.
2. A quantidade de cidades varia: monto uma lista de tarefas e abro com `*`.
3. Quero saber de qual cidade é cada temperatura. Como a ordem é mantida, `zip` junta os dois, e `dict` transforma os pares em dicionário.

## O código
```python
import asyncio

async def consultar_clima(cidade):
    await asyncio.sleep(0.05)
    dados = {"Recife": 30, "Gramado": 12}
    return dados[cidade]

async def painel(cidades):
    tarefas = [consultar_clima(c) for c in cidades]
    temperaturas = await asyncio.gather(*tarefas)
    return dict(zip(cidades, temperaturas))

print(asyncio.run(painel(["Recife", "Gramado"])))
```
```saida
{'Recife': 30, 'Gramado': 12}
```
=== EXERCICIO ===
Você está criando um **comparador de preços**. O usuário digita o nome de um produto e o site consulta várias lojas. Cada loja demora para responder, e a versão atual consulta uma de cada vez. Com oito lojas, ninguém espera até o fim.

A função `consultar_preco(loja)` já existe e simula a demora.

## O que fazer
Complete `melhor_oferta(lojas)`:

- consulte **todas as lojas ao mesmo tempo**;
- devolva um par com o **nome da loja mais barata e o preço**.

A lista terá sempre pelo menos uma loja.
```texto
await melhor_oferta(["Alfa", "Beta", "Gama"])  → ("Beta", 79)
```
