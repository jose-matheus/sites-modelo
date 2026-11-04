(function(){
  var WA = "5588992379758";
  function waLink(msg){ return "https://wa.me/" + WA + "?text=" + encodeURIComponent(msg); }

  // links simples de WhatsApp com mensagem padrão por página
  document.querySelectorAll("[data-wa]").forEach(function(a){
    a.href = waLink(a.getAttribute("data-wa") || "Oi! Vim pelo site da Zunmo e quero saber mais sobre o site para o meu negócio.");
    a.target = "_blank"; a.rel = "noopener";
  });

  // máscara simples de telefone
  var tel = document.getElementById("f-whats");
  if (tel) tel.addEventListener("input", function(){
    var d = tel.value.replace(/\D/g, "").slice(0, 11);
    var r = d;
    if (d.length > 2) r = "(" + d.slice(0,2) + ") " + d.slice(2);
    if (d.length > 7) r = "(" + d.slice(0,2) + ") " + d.slice(2, d.length - 4) + "-" + d.slice(-4);
    tel.value = r;
  });

  var form = document.querySelector("form.lead");
  if (!form) return;
  form.addEventListener("submit", function(ev){
    ev.preventDefault();
    var f = form.elements, erro = form.querySelector(".erro");
    var dados = {
      nome: f.nome.value.trim(),
      negocio: f.negocio.value.trim(),
      whatsapp: f.whatsapp.value.replace(/\D/g, ""),
      cidade: f.cidade.value,
      site: f.site.value,
      origem: location.pathname,
      empresa_site: f.empresa_site.value // honeypot
    };
    if (!dados.nome || !dados.negocio || dados.whatsapp.length < 10 || !dados.cidade) {
      erro.textContent = "Preencha nome, negócio, WhatsApp com DDD e cidade.";
      erro.style.display = "block"; return;
    }
    erro.style.display = "none";
    var btn = form.querySelector("button[type=submit]");
    btn.disabled = true; btn.textContent = "Enviando…";
    var msg = "Oi! Sou " + dados.nome + ", da " + dados.negocio + " (" + dados.cidade + "). Quero a prévia grátis do meu site.";
    var link = waLink(msg);
    form.querySelector(".ok a").href = link;
    var fim = function(){
      form.classList.add("feito");
      try { if (window.gtag) gtag("event", "generate_lead", { cidade: dados.cidade }); } catch(e){}
      setTimeout(function(){ location.href = link; }, 900);
    };
    var ctrl = window.AbortController ? new AbortController() : null;
    var t = setTimeout(function(){ if (ctrl) ctrl.abort(); }, 6000);
    fetch("/api/lead", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(dados), signal: ctrl ? ctrl.signal : undefined })
      .catch(function(){})
      .then(function(){ clearTimeout(t); fim(); });
  });
})();
