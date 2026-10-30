(function () {
  var S = window.SITE;
  var q = new URLSearchParams(location.search);
  var nome = (q.get("n") || S.defaultName).slice(0, 80);
  var wa = (q.get("w") || "").replace(/\D/g, "");
  var end = (q.get("e") || "").slice(0, 140);
  var cidade = q.get("c") || S.defaultCity || "";
  var nota = q.get("r");
  var aval = q.get("a");
  var preview = q.get("n") && q.get("p") !== "0";

  var I = {
    check: '<path d="M20 6 9 17l-5-5"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    pin: '<path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    shield: '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    star: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9L12 3Z"/>',
    wa: '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/>'
  };
  function ic(name) {
    var p = I[name] || S.icons[name] || I.check;
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + "</svg>";
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  var waLink = "https://wa.me/" + wa + "?text=" + encodeURIComponent(S.waText.replace("{n}", nome));
  var root = document.documentElement.style;
  Object.keys(S.colors).forEach(function (k) { root.setProperty("--" + k, S.colors[k]); });
  document.title = nome + " | " + S.title + (cidade ? " em " + cidade : "");

  var ratingHtml = "";
  if (nota) {
    ratingHtml = '<div class="rating"><span class="stars">★★★★★</span><span><b>' + esc(nota.replace(".", ",")) +
      "</b> no Google" + (aval ? " · " + esc(aval) + " avaliações" : "") + "</span></div>";
  }
  var localTxt = end ? esc(end) + (cidade ? " — " + esc(cidade) : "") : (cidade ? "Atendemos toda a região de " + esc(cidade) : "Atendemos toda a região");
  var mapQ = encodeURIComponent((end ? end + ", " : "") + (cidade || ""));

  var h = "";
  if (preview) h += '<div class="ribbon">Prévia gratuita do novo site da <b>' + esc(nome) + "</b>, feita sob medida para vocês</div>";
  h += '<header class="top"><div class="wrap"><a class="brand" href="#"><span class="mark">' + ic("logo") + '</span><span class="name">' + esc(nome) + "</span></a>" +
    '<nav class="links"><a href="#servicos">Serviços</a><a href="#como">Como funciona</a><a href="#local">Onde estamos</a></nav>' +
    '<a class="btn btn-wa btn-sm" href="' + waLink + '" target="_blank" rel="noopener">' + ic("wa") + "<span>Chamar no WhatsApp</span></a></div></header>";
  h += '<section class="hero"><div class="wrap"><div><span class="eyebrow">' + ic("pin") + esc(S.eyebrow) + (cidade ? " em " + esc(cidade) : "") + "</span>" +
    "<h1>" + S.headline + '</h1><p class="lead">' + esc(S.lead) + "</p>" +
    '<div class="ctas"><a class="btn btn-wa" href="' + waLink + '" target="_blank" rel="noopener">' + ic("wa") + esc(S.cta) + '</a><a class="btn btn-ghost" href="#servicos">Ver serviços</a></div>' + ratingHtml + "</div>" +
    '<div class="hero-card"><h3>' + esc(S.cardTitle) + "</h3><p>" + esc(S.cardText) + "</p><ul>" +
    S.cardList.map(function (t) { return "<li>" + ic("check") + "<span>" + esc(t) + "</span></li>"; }).join("") +
    '</ul><a class="btn btn-wa" href="' + waLink + '" target="_blank" rel="noopener">' + ic("wa") + "Pedir orçamento grátis</a></div></div></section>";
  h += '<section id="servicos"><div class="wrap"><div class="sec-head"><span class="eyebrow">Serviços</span><h2>' + esc(S.servicesTitle) + "</h2><p>" + esc(S.servicesText) + '</p></div><div class="grid">' +
    S.services.map(function (s) { return '<div class="card"><div class="ic">' + ic(s[0]) + "</div><h3>" + esc(s[1]) + "</h3><p>" + esc(s[2]) + "</p></div>"; }).join("") + "</div></div></section>";
  h += '<section class="why"><div class="wrap"><div class="grid">' +
    S.why.map(function (w) { return '<div class="item"><h3>' + esc(w[0]) + "</h3><p>" + esc(w[1]) + "</p></div>"; }).join("") + "</div></div></section>";
  h += '<section id="como"><div class="wrap"><div class="sec-head"><span class="eyebrow">Como funciona</span><h2>Simples, rápido e sem complicação</h2></div><div class="steps">' +
    S.steps.map(function (s) { return '<div class="step"><h3>' + esc(s[0]) + "</h3><p>" + esc(s[1]) + "</p></div>"; }).join("") + "</div></div></section>";
  h += '<section id="local" class="local"><div class="wrap"><div class="info"><span class="eyebrow">Onde estamos</span><h2>Venha até nós ou chame no WhatsApp</h2>' +
    '<div class="row">' + ic("pin") + "<span>" + localTxt + "</span></div>" +
    '<div class="row">' + ic("clock") + "<span>" + esc(S.hours) + "</span></div>" +
    '<div class="row">' + ic("shield") + "<span>" + esc(S.guarantee) + "</span></div>" +
    '<a class="btn btn-wa" style="align-self:flex-start;margin-top:auto" href="' + waLink + '" target="_blank" rel="noopener">' + ic("wa") + "Falar agora</a></div>" +
    '<div class="map"><iframe loading="lazy" title="Mapa" src="https://www.google.com/maps?q=' + mapQ + '&output=embed"></iframe></div></div></section>';
  h += '<section class="cta-final"><div class="wrap"><h2>' + esc(S.finalTitle) + "</h2><p>" + esc(S.finalText) + '</p><a class="btn btn-wa" href="' + waLink + '" target="_blank" rel="noopener">' + ic("wa") + esc(S.cta) + "</a></div></section>";
  h += '<footer><div class="wrap"><span>© ' + new Date().getFullYear() + " " + esc(nome) + "</span><span>" + esc(S.title) + (cidade ? " em " + esc(cidade) : "") + "</span></div></footer>";
  h += '<a class="wa-float" href="' + waLink + '" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">' + ic("wa") + "</a>";
  document.getElementById("app").innerHTML = h;
})();
