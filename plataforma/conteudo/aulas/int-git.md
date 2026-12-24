`trabalho.py`, `trabalho_final.py`, `trabalho_final_AGORA_VAI.py`. Quase todo mundo já passou por isso. O **Git** resolve o problema: ele guarda o histórico de um projeto, permite voltar a qualquer versão e deixa várias pessoas trabalharem juntas sem uma apagar o trabalho da outra.

## Git e GitHub não são a mesma coisa
- **Git** é o programa que roda no seu computador e guarda o histórico.
- **GitHub** é um site que hospeda projetos feitos com Git. Funciona como vitrine e cópia de segurança.

## Os três lugares
Entender isso evita quase toda a confusão. Imagine que você vai enviar uma encomenda:

1. **Pasta de trabalho:** a mesa, com tudo o que você está mexendo.
2. **Área de preparação** (*staging*): a caixa aberta, com o que você escolheu enviar.
3. **Repositório:** a encomenda lacrada e etiquetada, guardada no histórico.

`git add` coloca na caixa. `git commit` lacra e etiqueta.

## Começando
```texto
git init
```
Transforma a pasta em um **repositório**. Você roda uma vez só, por projeto.

## O ciclo do dia a dia
```texto
git status
git add .
git commit -m "Corrige o cálculo do frete"
```
- `git status` mostra o que mudou. Use à vontade, ele não altera nada.
- `git add .` prepara todos os arquivos da pasta. O ponto significa "aqui". Para um só: `git add app.py`.
- `git commit -m "..."` grava uma versão com uma mensagem que explica a mudança.

> Uma boa mensagem completa a frase "este commit...": *corrige o frete*, *adiciona a tela de login*. Evite "ajustes" e "teste".

`git log --oneline` mostra o histórico, uma linha por commit.

## Branches: linhas paralelas
Um **branch** é uma cópia de trabalho em que você pode experimentar sem mexer na versão principal, que normalmente se chama `main`.
```texto
git switch -c nova-tela
```
O `-c` vem de *create*: cria o branch `nova-tela` e já entra nele. Sem o `-c`, `git switch main` apenas troca para um branch que já existe. Em tutoriais mais antigos você verá `git checkout -b nova-tela`, que faz o mesmo.

Quando a novidade estiver pronta, você volta e junta:
```texto
git switch main
git merge nova-tela
```
## Enviando para o GitHub
```texto
git push
```
Envia seus commits. `git pull` faz o contrário: traz os que estão lá.

## Erros comuns
- Fazer `commit` sem `add` antes. Não há nada na caixa para lacrar.
- Enviar senhas e chaves de API. Coloque esses arquivos no `.gitignore`. O histórico guarda tudo, mesmo que você apague depois.
- Acumular uma semana de mudanças em um commit só.

## Resumo
- `init` começa, `add` prepara e `commit -m` grava.
- `switch -c nome` cria um branch e entra nele.
- `status` mostra a situação e nunca estraga nada.
=== EXEMPLO ===
**O problema:** Bruna já tem um repositório com o site da família. Ela alterou o arquivo `index.html` e quer gravar só essa mudança. Depois, quer testar um tema novo sem arriscar o site que está funcionando.

## Como pensar
1. O repositório já existe, então não preciso de `git init`.
2. Só um arquivo interessa: `git add index.html`, em vez do ponto.
3. Gravo com uma mensagem que explique a mudança.
4. Para experimentar com segurança, crio um branch e entro nele.

## Os comandos
```texto
git add index.html
git commit -m "Atualiza as fotos da página inicial"
git switch -c tema-novo
```
Se o tema ficar ruim, Bruna volta com `git switch main` e o site está intacto.
=== EXERCICIO ===
Seu primeiro projeto de verdade, uma calculadora de gastos, está funcionando. Mas ele existe só em uma pasta, sem nenhum histórico. Você quer adicionar uma tela de login e tem medo de estragar o que já funciona.

## O que fazer
Escreva os comandos, **um por linha**, nesta ordem:

1. Iniciar o repositório na pasta.
2. Preparar **todos** os arquivos.
3. Gravar o primeiro commit, com uma mensagem.
4. Criar o branch `tela-login` e já entrar nele.

A plataforma confere o que você escreveu, sem executar.
