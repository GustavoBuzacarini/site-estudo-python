"""Analisa e executa o código enviado e decide a cor: verde, laranja ou vermelho."""
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

EXECUTOR = Path(__file__).with_name("executor.py")
LIMITE_SEGUNDOS = 5

MENSAGENS = {
    "verde": "Parabéns! Está tudo correto. 🎉",
    "laranja": "Foi por pouco! Veja o que ajustar.",
    "vermelho": "Ainda falta bastante. Respire, releia a lição e tente de novo.",
}

DICAS_DE_ERRO = {
    "IndentationError": "Confira os espaços no começo das linhas: use 4 espaços dentro de blocos.",
    "SyntaxError": "Procure dois-pontos, parênteses ou aspas faltando na linha indicada ou na anterior.",
    "NameError": "Um nome foi usado sem existir. Confira a grafia e se a variável foi criada antes.",
    "TypeError": "Você misturou tipos ou passou argumentos errados. Confira os parâmetros da função.",
    "IndexError": "Você acessou uma posição que não existe na lista.",
    "KeyError": "A chave não existe no dicionário. Tente .get() ou verifique antes.",
    "ZeroDivisionError": "Trate o caso de divisão por zero.",
    "AttributeError": "Esse objeto não tem o método ou atributo usado. Confira o nome.",
}


def _texto_docker_git(codigo):
    """Remove comentários, para que um comentário não conte como resposta."""
    return "\n".join(l for l in codigo.splitlines() if not l.strip().startswith("#"))


def _nome_chamada(no):
    alvo = no.func if isinstance(no, ast.Call) else no
    if isinstance(alvo, ast.Attribute):
        return alvo.attr
    return getattr(alvo, "id", "")


def cumpre(arvore, regra, alvo):
    """Verifica se o código usa o recurso pedido na lição."""
    nos = list(ast.walk(arvore))
    funcoes = [n for n in nos if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    tipos = {
        "for": ast.For, "while": ast.While, "if": ast.If, "fstring": ast.JoinedStr,
        "comprehension": (ast.ListComp, ast.DictComp, ast.SetComp),
        "try": ast.Try, "with": ast.With, "classe": ast.ClassDef,
        "async": ast.AsyncFunctionDef, "await": ast.Await,
    }
    if regra in tipos:
        return any(isinstance(n, tipos[regra]) for n in nos)
    if regra == "chama":
        return any(isinstance(n, ast.Call) and _nome_chamada(n) == alvo for n in nos)
    if regra == "operador":
        return any(isinstance(n, (ast.BinOp, ast.AugAssign)) and type(n.op).__name__ == alvo for n in nos)
    if regra == "recebe":
        return any(a.arg == alvo for f in funcoes for a in f.args.args)
    if regra == "anotado":
        for f in funcoes:
            if f.name == alvo:
                return f.returns is not None and all(a.annotation for a in f.args.args)
        return False
    if regra == "rota":
        metodo, caminho = alvo
        return any(isinstance(d, ast.Call) and _nome_chamada(d) == metodo and d.args
                   and isinstance(d.args[0], ast.Constant) and d.args[0].value == caminho
                   for f in funcoes for d in f.decorator_list)
    if regra == "devolve":
        for n in nos:
            if isinstance(n, ast.Return) and isinstance(n.value, ast.Dict):
                try:
                    if ast.literal_eval(n.value) == alvo:
                        return True
                except ValueError:
                    pass
        return False
    if regra == "modelo":
        classe, campo, tipo = alvo
        return any(isinstance(n, ast.ClassDef) and n.name == classe
                   and any(_nome_chamada(b) == "BaseModel" for b in n.bases)
                   and any(isinstance(c, ast.AnnAssign) and getattr(c.target, "id", "") == campo
                           and getattr(c.annotation, "id", "") == tipo
                           for c in n.body) for n in nos)
    if regra == "parametro":
        return any(getattr(a.annotation, "id", "") == alvo for f in funcoes for a in f.args.args)
    if regra == "decorador":
        return any(_nome_chamada(d) == alvo for f in funcoes for d in f.decorator_list)
    raise ValueError(f"regra desconhecida: {regra}")


def _resposta(nivel, itens, dicas, saida="", executado=True):
    return {"nivel": nivel, "mensagem": MENSAGENS[nivel], "itens": itens,
            "dicas": list(dict.fromkeys(dicas)), "saida": saida, "executado": executado}


def _por_proporcao(ok, total):
    if ok == total:
        return "verde"
    return "laranja" if ok / total >= 0.5 else "vermelho"


def _rodar(codigo, testes):
    with tempfile.TemporaryDirectory() as pasta:
        entrada, saida = Path(pasta, "entrada.json"), Path(pasta, "saida.json")
        entrada.write_text(json.dumps({"codigo": codigo, "testes": testes}), encoding="utf-8")
        ambiente = dict(os.environ, PYTHONIOENCODING="utf-8")
        try:
            subprocess.run([sys.executable, "-I", "-X", "utf8", str(EXECUTOR), str(entrada), str(saida)],
                           cwd=pasta, env=ambiente, stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=LIMITE_SEGUNDOS)
        except subprocess.TimeoutExpired:
            return "tempo"
        if not saida.exists():
            return None
        return json.loads(saida.read_text(encoding="utf-8"))


def _corrigir_texto(exercicio, codigo):
    """Git e Docker: confere o texto, sem executar."""
    limpo = _texto_docker_git(codigo)
    itens, dicas = [], []
    for nome, padrao, dica in exercicio["checagens"]:
        ok = re.search(padrao, limpo, re.MULTILINE) is not None
        itens.append({"nome": nome, "ok": ok, "detalhe": "" if ok else dica})
        if not ok:
            dicas.append(dica)
    ok = sum(i["ok"] for i in itens)
    return _resposta(_por_proporcao(ok, len(itens)), itens, dicas, executado=False)


def corrigir(exercicio, codigo):
    inicial = exercicio.get("inicial", "")
    if not codigo.strip() or codigo.strip() == inicial.strip():
        return _resposta("vermelho", [], ["Escreva sua solução antes de enviar."])
    if exercicio["tipo"] == "texto":
        return _corrigir_texto(exercicio, codigo)

    try:
        arvore = ast.parse(codigo)
    except (SyntaxError, ValueError) as erro:
        tipo = type(erro).__name__
        linha = getattr(erro, "lineno", None)
        estrutura = exercicio.get("nome", "") and exercicio["nome"] in codigo
        item = {"nome": "O Python consegue ler o código", "ok": False,
                "detalhe": f"{tipo} na linha {linha}: {getattr(erro, 'msg', erro)}"}
        return _resposta("laranja" if estrutura else "vermelho", [item],
                         [DICAS_DE_ERRO.get(tipo, DICAS_DE_ERRO["SyntaxError"])], executado=False)

    faltando = [msg for regra, alvo, msg in exercicio.get("requer", [])
                if not cumpre(arvore, regra, alvo)]

    if exercicio["tipo"] == "analise":  # FastAPI: confere a estrutura, sem executar
        total = len(exercicio["requer"])
        itens = [{"nome": msg, "ok": msg not in faltando, "detalhe": ""}
                 for _, _, msg in exercicio["requer"]]
        return _resposta(_por_proporcao(total - len(faltando), total), itens, faltando, executado=False)

    resultado = _rodar(codigo, exercicio["testes"])
    if resultado == "tempo":
        return _resposta("laranja", [], [
            f"O código passou de {LIMITE_SEGUNDOS} segundos. Há um laço que nunca termina? "
            "Confira se a condição do while muda a cada volta."])
    if resultado is None:
        return _resposta("vermelho", [], ["O programa encerrou sozinho. Remova exit() ou os._exit()."])

    itens, dicas = [], []
    if resultado["erro"]:
        onde = f" (linha {resultado['linha']})" if resultado["linha"] else ""
        itens.append({"nome": "O código roda sem erro", "ok": False, "detalhe": resultado["erro"] + onde})
    for teste in resultado["testes"]:
        itens.append({"nome": teste["nome"], "ok": teste["ok"], "detalhe": teste["detalhe"]})

    textos = [resultado["erro"] or ""] + [t["detalhe"] for t in resultado["testes"]]
    for texto in textos:
        tipo = texto.split(":")[0]
        if tipo in DICAS_DE_ERRO:
            dicas.append(DICAS_DE_ERRO[tipo])

    total = len(resultado["testes"])
    ok = sum(t["ok"] for t in resultado["testes"])
    imprimiu = ok < total and any(t["imprimiu"] and "None" in t["detalhe"] for t in resultado["testes"])
    if imprimiu:
        dicas.append("Sua função mostra o valor com print, mas precisa devolvê-lo com return.")
    dicas.extend(faltando)
    if ok < total and not dicas:
        dicas.append("Compare o esperado com o obtido nos testes que falharam, um de cada vez.")

    if resultado["erro"]:
        nivel = "vermelho"
    elif ok == total:
        nivel = "laranja" if faltando else "verde"
    elif imprimiu:
        nivel = "laranja"
    else:
        nivel = _por_proporcao(ok, total)
    return _resposta(nivel, itens, dicas, resultado["saida"])
