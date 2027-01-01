"use strict";

let placar=0, rodada=0;
function calcular(v){
  const recebido=+v.recebido, usado=+v.usado;
  if(!(recebido>=0)||!(usado>=0)) return {erro:"Valores não podem ser negativos."};
  const liberado=Math.max(0,Math.min(recebido,7000-usado));
  const texto=(v.mensagem||"").toLowerCase();
  const sinais=["pede codigo","pede taxa","link fora do aplicativo",
    "urgencia para destravar","numero desconhecido"].filter(s=>texto.includes(s));
  rodada++; if(sinais.length) placar+=sinais.length*10;
  return {titulo:sinais.length?"Falso aviso reconhecido":"Sem sinal conhecido",
    selo:"Placar "+placar+" na rodada "+rodada,
    linhas:["Liberado agora: R$ "+liberado.toFixed(2),
    "Retido até às 6h do primeiro dia útil: R$ "+(recebido-liberado).toFixed(2),
    sinais.length?"Sinais: "+sinais.join(", ")+". Não clicar, não pagar taxa, não passar código."
      :"Conferir só dentro do aplicativo do banco."]};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  const caixa = document.getElementById("resultado");
  const aviso = document.createElement("p"); aviso.className = "carregando";
  aviso.textContent = "Carregando a conferência do teto..."; caixa.replaceChildren(aviso);
  requestAnimationFrame(() => mostrar(calcular({
    recebido: document.getElementById("f-recebido").type === "checkbox" ? document.getElementById("f-recebido").checked : document.getElementById("f-recebido").value,
    usado: document.getElementById("f-usado").type === "checkbox" ? document.getElementById("f-usado").checked : document.getElementById("f-usado").value,
    mensagem: document.getElementById("f-mensagem").type === "checkbox" ? document.getElementById("f-mensagem").checked : document.getElementById("f-mensagem").value
  })));
});
mostrar(calcular({
    recebido: document.getElementById("f-recebido").type === "checkbox" ? document.getElementById("f-recebido").checked : document.getElementById("f-recebido").value,
    usado: document.getElementById("f-usado").type === "checkbox" ? document.getElementById("f-usado").checked : document.getElementById("f-usado").value,
    mensagem: document.getElementById("f-mensagem").type === "checkbox" ? document.getElementById("f-mensagem").checked : document.getElementById("f-mensagem").value
}));
