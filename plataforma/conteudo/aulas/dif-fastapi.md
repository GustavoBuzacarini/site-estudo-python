Quando você abre um aplicativo de comida, ele não guarda os restaurantes no celular. Ele **pergunta a um servidor**. O programa que recebe essas perguntas e responde é uma **API**. Toda aplicação de IA que alguém usa pela internet tem uma por trás.

## Como a conversa funciona
A conversa usa o protocolo **HTTP**. O aplicativo, chamado de **cliente**, faz um **pedido**, e o servidor devolve uma **resposta**. Todo pedido tem um **método** e um **caminho**:

| Método | Para quê | Exemplo |
|---|---|---|
| `GET` | buscar | `GET /produtos` |
| `POST` | criar ou enviar dados | `POST /produtos` |
| `PUT` | atualizar | `PUT /produtos/7` |
| `DELETE` | apagar | `DELETE /produtos/7` |

A resposta traz os dados, geralmente em **JSON**, e um **código**: `200` deu certo, `404` não encontrado, `422` dados inválidos, `500` erro no servidor.

Uma API organizada dessa forma é chamada de **REST**.

## A menor API possível
```codigo
from fastapi import FastAPI

app = FastAPI()

@app.get("/ola")
def ola():
    return {"mensagem": "Olá!"}
```
- `app = FastAPI()` cria a aplicação.
- `@app.get("/ola")` é um **decorador**. Ele diz: "quando chegar um GET em /ola, chame a função abaixo".
- O dicionário devolvido vira JSON automaticamente.

## Rodando no seu computador
```texto
pip install fastapi uvicorn
uvicorn main:app --reload
```
O **uvicorn** é o servidor que fica no ar esperando pedidos. `main:app` significa "no arquivo main.py, use a variável app". `--reload` reinicia quando você salva.

Abra `http://127.0.0.1:8000/docs`: o FastAPI cria sozinho uma página para **testar a sua API**.

## Caminhos com partes variáveis
Para buscar o produto 7, você não cria uma rota para cada número. Coloque um nome entre chaves e use **o mesmo nome** como parâmetro da função.
```codigo
@app.get("/produtos/{produto_id}")
def ver_produto(produto_id: int):
    return {"id": produto_id}
```
Um pedido a `/produtos/7` chama a função com `produto_id` valendo 7. Como a anotação é `int`, o FastAPI converte o texto e recusa `/produtos/abc` com o código 422. É aqui que a tipagem faz diferença de verdade.

## Recebendo dados com POST
```codigo
produtos = []

@app.post("/produtos")
def criar_produto(dados: dict):
    produtos.append(dados)
    return {"total": len(produtos)}
```
Os dados chegam no **corpo** do pedido. Aqui aceitamos qualquer dicionário. Na próxima lição, você vai exigir um formato certo.

> A lista `produtos` some quando o servidor reinicia. Em um projeto real, os dados vão para um banco de dados.

## A rota de saúde
Quase toda API tem uma rota simples que só responde "estou viva". Ferramentas de hospedagem consultam essa rota a cada poucos segundos e reiniciam o servidor se ela não responder.

## Erros comuns
- Esquecer o `@` ou deixar uma linha em branco e outra função entre o decorador e a função dele.
- Usar nomes diferentes no caminho e no parâmetro: `{produto_id}` e `id`.
- Usar `GET` para criar coisas. `GET` só deve ler.

## Resumo
- `app = FastAPI()` cria a API.
- `@app.get` e `@app.post` ligam caminhos a funções.
- `{nome}` no caminho vira parâmetro.
=== EXEMPLO ===
**O problema:** uma biblioteca quer que o aplicativo dos leitores mostre os livros. Ele precisa listar todos, ver um pelo número e permitir que a equipe cadastre novos.

## Como pensar
1. São três ações, então três rotas.
2. Listar é leitura: `GET /livros`.
3. Ver um só também é leitura, mas o número varia: `GET /livros/{livro_id}`.
4. Cadastrar envia dados: `POST /livros`. O caminho é o mesmo da listagem, e o que muda é o método.

## O código
```codigo
from fastapi import FastAPI

app = FastAPI()
livros = {1: "Dom Casmurro"}

@app.get("/livros")
def listar():
    return livros

@app.get("/livros/{livro_id}")
def ver(livro_id: int):
    return {"titulo": livros.get(livro_id)}

@app.post("/livros")
def cadastrar(dados: dict):
    novo_id = len(livros) + 1
    livros[novo_id] = dados["titulo"]
    return {"id": novo_id}
```
=== EXERCICIO ===
O restaurante **Sabor de Casa** quer um aplicativo próprio, para não pagar mais taxa aos aplicativos de entrega. Você ficou com o servidor. O aplicativo precisa enviar pedidos, acompanhar um pedido pelo número, e a hospedagem exige uma rota de saúde.

## O que fazer
Crie a variável `app` com `FastAPI()` e três rotas:

- `GET /saude`, que devolve exatamente `{"status": "ok"}`.
- `GET /pedidos/{pedido_id}`, para acompanhar um pedido. A função recebe `pedido_id` e pode devolver um dicionário à sua escolha.
- `POST /pedidos`, para enviar um pedido novo. Também pode devolver o que você quiser.

A plataforma confere a estrutura do código, sem executar.
