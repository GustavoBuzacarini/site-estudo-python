"use strict";
const $ = id => document.getElementById(id);
const NOMES = { verde: "concluído", laranja: "quase lá", vermelho: "em andamento" };
let niveis = [], licoes = [], atual = null, relogio = null;

function el(tag, texto, classe) {
  const e = document.createElement(tag);
  if (texto !== undefined) e.textContent = texto;
  if (classe) e.className = classe;
  return e;
}

// Só `código` e **negrito**; o texto é escapado antes.
function formatar(t) {
  const s = t.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  return s.replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
}

async function api(caminho, corpo) {
  const opcoes = corpo ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : {};
  const r = await fetch(caminho, opcoes);
  if (!r.ok) throw new Error((await r.json()).erro || r.status);
  return r.json();
}

const rascunho = id => "rascunho:" + id;

function desenharMenu() {
  const menu = $("menu");
  menu.replaceChildren();
  for (const nivel of niveis) {
    const feitas = nivel.licoes.filter(l => l.status === "verde").length;
    menu.append(el("h3", `${nivel.titulo} · ${feitas}/${nivel.licoes.length}`));
    for (const l of nivel.licoes) {
      const b = el("button");
      b.type = "button";
      b.setAttribute("aria-current", l === atual);
      b.title = NOMES[l.status] || "não iniciado";
      b.append(el("span", "", "bolinha " + (l.status || "")), el("span", l.titulo));
      b.onclick = () => abrir(l);
      menu.append(b);
    }
  }
  const feitas = licoes.filter(l => l.status === "verde").length;
  $("barra").style.width = (100 * feitas / licoes.length) + "%";
  $("contagem").textContent = `${feitas} de ${licoes.length} concluídos`;
  $("situacao").textContent = atual ? NOMES[atual.status] || "não iniciado" : "";
}

function abrir(l) {
  atual = l;
  clearInterval(relogio);
  localStorage.setItem("ultima", l.id);
  $("titulo").textContent = l.titulo;
  $("dificuldade").textContent = "Dificuldade: " + l.dificuldade;
  $("licao").innerHTML = formatar(l.licao);
  $("enunciado").innerHTML = formatar(l.enunciado);
  $("exemplo").textContent = l.exemplo;
  $("aviso").hidden = l.tipo === "python";
  $("editor").value = localStorage.getItem(rascunho(l.id)) ?? l.codigo ?? l.inicial;
  $("retorno").hidden = true;
  $("painel-dicas").hidden = true;
  $("dicas").hidden = false;
  desenharMenu();
  document.querySelector("main").scrollTop = 0;
  atualizarDicas(l);  // retoma a contagem se as dicas já estavam ativas
}

function textoContagem(estado, segundos) {
  const m = Math.floor(segundos / 60), s = String(segundos % 60).padStart(2, "0");
  const intro = estado.liberadas.length ? "Tente aplicar. Próxima dica em " : "Pense um pouco no exercício. Primeira dica em ";
  return `${intro}${m}:${s} (${estado.liberadas.length}/${estado.total})`;
}

const botaoAgora = el("button", "Próxima dica agora", "botao-leve");
botaoAgora.type = "button";
botaoAgora.onclick = async () => {
  const l = atual;
  botaoAgora.disabled = true;
  try {
    const estado = await api("/api/dicas/adiantar", { id: l.id });
    if (atual === l) contar(l, estado);
  } catch (e) {
    alert("Não consegui buscar a dica. O app.py ainda está rodando? (" + e.message + ")");
  } finally {
    botaoAgora.disabled = false;
  }
};

const botaoResultado = el("button", "Ver resultado");
botaoResultado.type = "button";
botaoResultado.onclick = async () => {
  const l = atual;
  botaoResultado.disabled = true;
  try {
    const solucao = await api("/api/solucao?id=" + l.id);
    if (atual === l) mostrarSolucao(solucao);
  } catch (e) {
    alert("Não consegui buscar o resultado. O app.py ainda está rodando? (" + e.message + ")");
  } finally {
    botaoResultado.disabled = false;
  }
};

// Mostra no painel, sem mexer no que o aluno escreveu nem no status.
function mostrarSolucao(solucao) {
  const caixa = el("div");
  caixa.id = "solucao";
  const lista = el("ul");
  for (const t of solucao.explicacao) { const li = el("li"); li.innerHTML = formatar(t); lista.append(li); }
  caixa.append(el("strong", "✅ Exercício resolvido"), el("pre", solucao.codigo),
    el("strong", "Entenda o código"), lista,
    el("p", "Agora é com você: escreva a solução com as suas palavras no editor e envie para concluir a lição.", "aviso"));
  botaoResultado.replaceWith(caixa);
  caixa.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

function desenharDicas(estado, segundos) {
  const painel = $("painel-dicas");
  painel.hidden = !estado.ativo;
  $("dicas").hidden = estado.ativo;
  if (!estado.ativo) return;
  painel.replaceChildren(el("strong", "💡 Passo a passo"));
  const lista = el("ol");
  for (const d of estado.liberadas) { const li = el("li"); li.innerHTML = formatar(d); lista.append(li); }
  painel.append(lista);
  if (segundos !== null) {
    const texto = el("p", textoContagem(estado, segundos), "aviso");
    texto.id = "contagem-dica";
    painel.append(texto);
    painel.append(botaoAgora);
  } else {
    painel.append(el("p", "Essas são todas as dicas. Tente mais uma vez antes de ver o resultado.", "aviso"), botaoResultado);
  }
}

function contar(l, estado) {
  clearInterval(relogio);
  desenharDicas(estado, estado.proxima_em);
  if (!estado.ativo || estado.proxima_em === null) return;
  const fim = Date.now() + estado.proxima_em * 1000;
  relogio = setInterval(() => {
    const resta = Math.max(0, Math.round((fim - Date.now()) / 1000));
    if (resta === 0) { clearInterval(relogio); setTimeout(() => atualizarDicas(l), 600); }
    const texto = $("contagem-dica");
    if (texto) texto.textContent = textoContagem(estado, resta);
  }, 1000);
}

async function atualizarDicas(l) {
  const estado = await api("/api/dicas?id=" + l.id);
  if (atual === l) contar(l, estado);
}

function mostrarResultado(r) {
  const caixa = $("retorno");
  caixa.className = r.nivel;
  caixa.hidden = false;
  caixa.replaceChildren(el("h3", r.mensagem));
  if (r.itens.length) {
    const ul = el("ul");
    for (const i of r.itens) ul.append(el("li", `${i.ok ? "✅" : "❌"} ${i.nome}${i.detalhe ? " — " + i.detalhe : ""}`));
    caixa.append(ul);
  }
  if (r.dicas.length && r.nivel !== "verde") {
    caixa.append(el("strong", "O que ajustar:"));
    const ul = el("ul");
    for (const d of r.dicas) { const li = el("li"); li.innerHTML = formatar(d); ul.append(li); }
    caixa.append(ul);
  }
  if (r.saida) caixa.append(el("strong", "Saída do seu programa:"), el("pre", r.saida));
  caixa.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

async function enviar() {
  const l = atual, botao = $("enviar"), codigo = $("editor").value;
  if (botao.disabled) return;
  botao.disabled = true;
  botao.textContent = "Corrigindo…";
  try {
    const r = await api("/api/enviar", { id: l.id, codigo });
    l.status = r.status;
    l.codigo = codigo;
    if (atual === l) mostrarResultado(r);
    desenharMenu();
  } catch (e) {
    alert("Não consegui corrigir. O app.py ainda está rodando? (" + e.message + ")");
  } finally {
    botao.disabled = false;
    botao.textContent = "Enviar (Ctrl+Enter)";
  }
}

$("enviar").onclick = enviar;
$("dicas").onclick = async () => { const l = atual; const e = await api("/api/dicas/iniciar", { id: l.id }); if (atual === l) contar(l, e); };
$("reiniciar").onclick = () => {
  if (!confirm("Apagar o que você escreveu neste exercício?")) return;
  $("editor").value = atual.inicial;
  localStorage.setItem(rascunho(atual.id), atual.inicial);
  $("retorno").hidden = true;
};
$("proxima").onclick = () => abrir(licoes[(licoes.indexOf(atual) + 1) % licoes.length]);
$("editor").oninput = () => localStorage.setItem(rascunho(atual.id), $("editor").value);
$("editor").onkeydown = e => {
  const ed = e.target;
  if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); enviar(); return; }
  if (e.key === "Tab" && !e.shiftKey) { e.preventDefault(); document.execCommand("insertText", false, "    "); }
  if (e.key === "Enter") {
    const linha = ed.value.slice(0, ed.selectionStart).split("\n").pop();
    const recuo = linha.match(/^ */)[0] + (linha.trimEnd().endsWith(":") ? "    " : "");
    e.preventDefault();
    document.execCommand("insertText", false, "\n" + recuo);
  }
  if (e.key === "Escape") ed.blur();
};

function tema(nome) {
  document.documentElement.dataset.tema = nome;
  $("tema").textContent = nome === "escuro" ? "Tema claro" : "Tema escuro";
  localStorage.setItem("tema", nome);
}
$("tema").onclick = () => tema(document.documentElement.dataset.tema === "escuro" ? "claro" : "escuro");

(async () => {
  tema(localStorage.getItem("tema") || "escuro");
  niveis = (await api("/api/curso")).niveis;
  licoes = niveis.flatMap(n => n.licoes);
  abrir(licoes.find(l => l.id === localStorage.getItem("ultima")) || licoes[0]);
})().catch(e => { $("titulo").textContent = "Erro ao carregar: " + e.message; });
