Imagine um aplicativo de entregas. Ele precisa lembrar o nome do cliente, o número do pedido e o tempo de chegada, e usar esses dados em várias telas. Para lembrar de algo, o programa usa **variáveis**.

## O que é uma variável
Pense em uma caixa com etiqueta. A etiqueta é o **nome** da variável e o conteúdo é o **valor**.
```python
cidade = "Recife"
print(cidade)
```
```saida
Recife
```
O sinal `=` aqui não significa "é igual a". Ele significa **guarde**: pegue o valor da direita e guarde no nome da esquerda.

Repare que `print(cidade)` não tem aspas. Com aspas, apareceria a palavra "cidade". Sem aspas, aparece o que está guardado nela.

## O valor pode mudar
```python
pontos = 10
pontos = pontos + 5
print(pontos)
```
```saida
15
```
O Python resolve primeiro o lado direito (`10 + 5`) e depois guarda o resultado no mesmo nome. O valor antigo é substituído.

## Tipos de valores
| Tipo | O que guarda | Exemplo |
|---|---|---|
| `str` | texto | `"Ana"` |
| `int` | número inteiro | `35` |
| `float` | número com casas decimais | `9.90` |
| `bool` | verdadeiro ou falso | `True` |

> No Python, a casa decimal usa **ponto**, não vírgula: `9.90`.

O tipo importa. `"5"` é um texto e `5` é um número. Para transformar um texto em número, use `int()`.
```python
quantidade = int("5")
print(quantidade + 1)
```
```saida
6
```
## Como dar bons nomes
- Use letras minúsculas e separe palavras com `_`: `preco_total`.
- Não comece com número nem use espaços.
- Escolha nomes que expliquem o conteúdo. `minutos` é melhor que `m`.

## f-strings: montando textos com variáveis
Uma **f-string** é um texto com espaços para preencher. Coloque a letra `f` antes das aspas e as variáveis entre chaves `{ }`.
```python
aluno = "Caio"
nota = 9
print(f"{aluno} tirou {nota} na prova.")
```
```saida
Caio tirou 9 na prova.
```
Você pode guardar a f-string em outra variável e até fazer contas dentro das chaves. Para mostrar valores em dinheiro, `:.2f` deixa sempre duas casas decimais.
```python
preco = 4.5
aviso = f"Dois cafés custam R$ {preco * 2:.2f}"
print(aviso)
```
```saida
Dois cafés custam R$ 9.00
```
## Erros comuns
```erro
nome = Ana              # faltaram as aspas: NameError
print("Oi, {nome}")     # faltou o f: mostra {nome} literalmente
"5" + 1                 # texto com número: TypeError
```
## Resumo
- `nome = valor` guarda um valor.
- Texto usa aspas e número não.
- `f"...{variavel}..."` monta textos com os valores guardados.
=== EXEMPLO ===
**O problema:** uma clínica manda lembretes de consulta. A frase é sempre a mesma, mas o paciente e o horário mudam. Digitar tudo à mão toma tempo e causa erros.

## Como pensar
1. O que muda de uma mensagem para outra? O nome do paciente e a hora. Cada um vira uma variável.
2. O que fica igual? O restante da frase, que vai na f-string.
3. Guardo a frase pronta em uma variável, para poder mostrar ou enviar depois.

## O código
```python
paciente = "Rosa"
hora = 14
lembrete = f"Oi, {paciente}! Sua consulta é hoje às {hora}h."
print(lembrete)
```
```saida
Oi, Rosa! Sua consulta é hoje às 14h.
```
Para o próximo paciente, basta trocar os valores das duas primeiras linhas. A frase se monta sozinha.
=== EXERCICIO ===
Você entrou para o time do **Já Chega**, um aplicativo de entregas. Os clientes reclamam que não sabem quando o pedido vai chegar. Sua primeira tarefa é montar a mensagem automática.

O pedido de teste é da cliente Marina, tem o número 482 e chega em 35 minutos. A mensagem deve ficar assim:
```texto
Olá, Marina! Seu pedido 482 chega em 35 minutos.
```
## O que fazer
- Guarde `Marina` em `cliente`.
- Guarde o número `482` em `pedido` e o número `35` em `minutos`.
- Monte a frase em `mensagem` com uma **f-string**, usando as três variáveis.
- Se quiser ver o resultado, termine com `print(mensagem)`.
