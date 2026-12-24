Quando um programa pergunta algo a uma IA pela internet, a resposta pode levar vários segundos. Nesse tempo, ele fica parado, sem fazer nada. Se 50 pessoas usam o seu site, a última esperaria as outras 49. A programação **assíncrona** aproveita o tempo de espera.

## A ideia: um garçom
Um garçom leva o pedido da mesa 1 para a cozinha. Ele não fica parado olhando o fogão. Enquanto o prato é feito, atende a mesa 2 e a mesa 3. É **um garçom só**, mas ele não desperdiça a espera.

- Código comum, ou **síncrono**: espera cada prato ficar pronto antes de ir à próxima mesa.
- Código **assíncrono**: enquanto espera, atende outra mesa.

> Async ajuda quando o programa **espera**: internet, banco de dados, arquivos. Para contas pesadas, não faz diferença.

## async def e await
```python
import asyncio

async def preparar_cafe():
    print("Água no fogo")
    await asyncio.sleep(0.1)
    print("Café pronto")
    return "café"

resultado = asyncio.run(preparar_cafe())
print(resultado)
```
```saida
Água no fogo
Café pronto
café
```
- `async def` cria uma função assíncrona, também chamada de **corrotina**.
- `await` significa "espere isto terminar e, enquanto isso, o programa pode cuidar de outras coisas".
- `asyncio.sleep(0.1)` simula uma espera de 0,1 segundo. É ótimo para treinar sem depender da internet.
- `asyncio.run(...)` dá a partida. Você usa uma vez, no início do programa.

## Chamar não é executar
Esta é a pegadinha principal. Chamar uma função `async` **não a executa**. Só cria a corrotina, como um pedido anotado e não entregue à cozinha.
```erro
resultado = preparar_cafe()
print(resultado)       # <coroutine object preparar_cafe at 0x...>
```
O que faz ela rodar é o `await`, ou o `asyncio.run`, no início de tudo.

## Uma função async chamando outra
Dentro de uma função `async`, use `await` para chamar outra e receber o valor.
```python
import asyncio

async def buscar_nome(codigo):
    await asyncio.sleep(0.01)
    return "Ana" if codigo == 1 else "Bia"

async def saudar(codigo):
    nome = await buscar_nome(codigo)
    return f"Olá, {nome}!"

print(asyncio.run(saudar(1)))
```
```saida
Olá, Ana!
```
O `await` **só funciona dentro** de uma função `async def`.

## Não use time.sleep
`time.sleep` congela o programa inteiro: é o garçom olhando o fogão. Em código assíncrono, use sempre `await asyncio.sleep`.

## Erros comuns
- Esquecer o `await`. Você recebe uma corrotina no lugar do valor.
- Usar `await` em uma função comum: `SyntaxError`.
- Achar que `async` acelera sozinho. O ganho vem ao fazer **várias esperas juntas**, assunto da próxima lição.

## Resumo
- `async def` cria a função e `await` espera o resultado.
- `asyncio.run(funcao())` dá a partida.
- Serve para programas que passam tempo esperando.
=== EXEMPLO ===
**O problema:** um aplicativo de corridas precisa consultar um serviço de mapas, que demora um pouco, e depois mostrar ao passageiro o tempo de chegada em uma frase.

## Como pensar
1. São duas tarefas: consultar o serviço e montar a frase. Duas funções.
2. A consulta espera pela rede, então é `async`. Simulo a demora com `asyncio.sleep`.
3. A segunda função depende do resultado da primeira, então usa `await`. Por isso também precisa ser `async`.

## O código
```python
import asyncio

async def consultar_mapa(destino):
    await asyncio.sleep(0.01)
    tempos = {"Centro": 12, "Praia": 25}
    return tempos[destino]

async def aviso(destino):
    minutos = await consultar_mapa(destino)
    return f"Chegada em {destino}: {minutos} minutos"

print(asyncio.run(aviso("Praia")))
```
```saida
Chegada em Praia: 25 minutos
```
=== EXERCICIO ===
Uma clínica quer um assistente de IA no site para responder dúvidas. Ainda não há contrato com nenhuma empresa de IA, mas o time quer deixar tudo pronto. Você vai criar uma **versão simulada**: ela espera um pouco, como a IA de verdade, e devolve uma resposta de mentira. Depois, basta trocar o miolo da função.

## O que fazer
Crie duas funções assíncronas:

- `perguntar_ia(pergunta)`: espera `0.01` segundo com `asyncio.sleep` e devolve `"Resposta para: "` seguido da pergunta.
- `atender(paciente, pergunta)`: chama `perguntar_ia`, espera a resposta e devolve o nome do paciente, dois-pontos e a resposta.

```texto
await perguntar_ia("Abre hoje?")     → "Resposta para: Abre hoje?"
await atender("Rosa", "Abre hoje?")  → "Rosa: Resposta para: Abre hoje?"
```
Você não precisa usar `asyncio.run`. A plataforma dá a partida.
