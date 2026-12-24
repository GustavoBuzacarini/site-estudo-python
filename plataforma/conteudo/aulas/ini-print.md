Um programa trabalha em silêncio: ele faz contas e guarda valores, mas você só enxerga alguma coisa se ele **mostrar**. No Python, quem mostra é o comando `print`. Ele é o primeiro que todo mundo aprende e continua útil para sempre, porque também serve para investigar erros.

## Como o print funciona
```python
print("Olá, mundo!")
```
```saida
Olá, mundo!
```
Essa linha tem três partes:

- `print` é o nome do comando.
- Os **parênteses** `( )` recebem o que você quer mostrar.
- As **aspas** `" "` dizem que aquilo é um texto. Elas não aparecem na tela.

No Python, um texto entre aspas se chama **string**. Você pode usar aspas duplas ou simples, desde que abra e feche com a mesma.

## O Python lê de cima para baixo
Cada `print` escreve em uma linha nova, na ordem em que aparece no código.
```python
print("Primeiro")
print("Segundo")
print("Terceiro")
```
```saida
Primeiro
Segundo
Terceiro
```
Um `print()` vazio pula uma linha.

## Textos e números
Números não precisam de aspas. Com aspas, o Python enxerga um texto. Sem aspas, enxerga um número e consegue fazer contas.
```python
print("2 + 3")
print(2 + 3)
```
```saida
2 + 3
5
```
## Mostrando várias coisas juntas
Separe com vírgula. O Python coloca um espaço entre os itens.
```python
print("Total:", 10 + 5, "reais")
```
```saida
Total: 15 reais
```
## Repetindo um texto
Multiplicar um texto por um número repete esse texto. É ótimo para desenhar linhas de separação.
```python
print("=" * 10)
```
```saida
==========
```
## Comentários
Tudo que vem depois de `#` é ignorado pelo Python. Serve para deixar anotações para quem lê o código, inclusive você daqui a um mês.
```python
# Mostra o nome da loja
print("Loja da Ana")
```
```saida
Loja da Ana
```
## Erros comuns
```erro
print("Olá)      # faltou fechar as aspas: SyntaxError
print(Olá)       # faltaram as aspas: NameError
Print("Olá")     # P maiúsculo: NameError
```
> O Python diferencia maiúsculas de minúsculas. `print` e `Print` são nomes diferentes.

## Resumo
- `print(...)` mostra algo na tela.
- Texto vai entre aspas e número não.
- Cada `print` escreve uma linha.
- A vírgula junta vários itens com espaço entre eles.
=== EXEMPLO ===
**O problema:** a academia Movimento quer que a tela da recepção mostre um aviso de boas-vindas com o horário do dia.

Queremos ver isto:
```texto
ACADEMIA MOVIMENTO
******************
Aberto até 22 horas
```
## Como pensar
1. São três linhas, então preciso de três `print`.
2. A segunda linha é o mesmo símbolo repetido 18 vezes. Posso usar `"*" * 18` em vez de digitar um por um.
3. Na terceira há um número no meio. Posso separar os itens com vírgula.

## O código
```python
print("ACADEMIA MOVIMENTO")
print("*" * 18)
print("Aberto até", 22, "horas")
```
```saida
ACADEMIA MOVIMENTO
******************
Aberto até 22 horas
```
=== EXERCICIO ===
A **Padaria do Bairro** comprou uma impressora de recibos e pediu sua ajuda. Um cliente levou pão francês por 8 reais e café por 5 reais, e o recibo precisa sair assim:
```texto
PADARIA DO BAIRRO
--------------------
Pão francês: R$ 8
Café: R$ 5
Total: R$ 13
```
## O que fazer
- Mostre as cinco linhas, exatamente nessa ordem.
- A segunda linha tem **20 tracinhos**. Use a repetição de texto.
- Capriche: no total, deixe o Python somar `8 + 5` em vez de digitar 13.
