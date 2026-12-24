Uma API que aceita qualquer coisa quebra rápido. Alguém envia a quantidade como `"três"`, esquece o endereço ou manda o preço negativo. Conferir campo por campo com `if` cansa e deixa buracos. O **Pydantic** faz essa conferência a partir de uma descrição dos dados.

## Descrevendo os dados com um modelo
Um **modelo** é uma classe que herda de `BaseModel`. Você lista os campos e os tipos.
```codigo
from pydantic import BaseModel

class Produto(BaseModel):
    nome: str
    preco: float
    disponivel: bool = True

p = Produto(nome="Caderno", preco="12.5")
print(p.preco + 1)     # 13.5
print(p.disponivel)    # True
```
- `(BaseModel)` faz a sua classe **herdar** os poderes do Pydantic. Você não precisa escrever `__init__`.
- `nome` e `preco` são **obrigatórios**, porque não têm valor padrão.
- `disponivel` é opcional e vale `True` se ninguém informar.
- O texto `"12.5"` foi **convertido** para número, porque dava para converter.

## Quando os dados estão errados
```codigo
Produto(nome="Caderno", preco="barato")
# ValidationError: preco - Input should be a valid number
```
O erro diz **qual campo** está errado e por quê. O dado inválido nem entra no sistema.

## Diferença para a tipagem comum
Em uma função normal, `preco: float` é só um aviso. No Pydantic, a anotação é **cobrada** na hora em que o programa roda.

## Junto com o FastAPI
Use o modelo como tipo do parâmetro. O FastAPI entende que os dados vêm no corpo do pedido e faz tudo sozinho.
```codigo
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Produto(BaseModel):
    nome: str
    preco: float

@app.post("/produtos")
def criar(produto: Produto):
    return {"mensagem": f"{produto.nome} cadastrado"}
```
O que acontece quando chega um pedido:

1. O FastAPI lê o JSON do corpo.
2. O Pydantic confere os campos.
3. Se algo estiver errado, a resposta é `422`, com a explicação, e a sua função **nem é chamada**.
4. Se estiver certo, `produto` chega pronto, e você usa `produto.nome` com ponto.

## Regras mais finas com Field
```codigo
from pydantic import BaseModel, Field

class Avaliacao(BaseModel):
    nota: int = Field(ge=1, le=5)
    comentario: str = Field(max_length=500)
```
`ge` é "maior ou igual" e `le` é "menor ou igual". A nota precisa ficar entre 1 e 5.

## Por que isso é essencial em IA
Uma IA devolve texto livre, mas um programa precisa de dados organizados. Você pode enviar um modelo do Pydantic e pedir a resposta naquele formato. Isso se chama **saída estruturada**, e o modelo ainda confere se a IA respondeu direito.

## Erros comuns
- Esquecer `(BaseModel)`. Vira uma classe comum, sem validação.
- Usar `=` no lugar de `:`. É `texto: str`.
- Esquecer a anotação no parâmetro da rota. Sem `produto: Produto`, o FastAPI não sabe o que validar.

## Resumo
- `class Nome(BaseModel):` com `campo: tipo` descreve os dados.
- Campo sem valor padrão é obrigatório.
- Na rota, `dados: Nome` ativa a validação.
=== EXEMPLO ===
**O problema:** um consultório recebe agendamentos pelo site. Já chegaram pedidos sem telefone e com a idade escrita por extenso, e a recepção não conseguia retornar.

## Como pensar
1. Quais dados preciso? Nome, telefone e idade. Todos obrigatórios, então sem valor padrão.
2. Telefone é `str`, e não número: pode começar com zero, ter parênteses e traço, e ninguém soma telefones.
3. Idade é `int`. Assim, "trinta" é recusado.
4. Observação é opcional: dou um valor padrão vazio.
5. O site envia dados, então a rota é `POST`, com o modelo como tipo do parâmetro.

## O código
```codigo
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Agendamento(BaseModel):
    nome: str
    telefone: str
    idade: int
    observacao: str = ""

@app.post("/agendamentos")
def agendar(pedido: Agendamento):
    return {"mensagem": f"Obrigado, {pedido.nome}!"}
```
=== EXERCICIO ===
Uma loja vai colocar um chat com IA no site. Nos testes, chegaram perguntas vazias e mensagens sem identificação do cliente, e cada chamada inútil à IA **custa dinheiro**. Você precisa garantir que só pedidos completos cheguem até ela.

O `app` já está criado.

## O que fazer
- Crie o modelo `Pergunta`, que herda de `BaseModel`, com dois campos obrigatórios: `cliente_id`, um número inteiro, e `texto`, um texto.
- Crie a rota `POST /perguntar`. A função recebe um parâmetro do tipo `Pergunta` e pode devolver um dicionário à sua escolha.

A plataforma confere a estrutura do código, sem executar.
