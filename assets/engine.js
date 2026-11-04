(function () {
  "use strict";
  var N = window.NICHO;
  var q = new URLSearchParams(location.search);
  var vk = N.variants[q.get("v")] ? q.get("v") : "1";
  var V = N.variants[vk];
  var nome = (q.get("n") || N.defaultName).slice(0, 80);
  var wa = (q.get("w") || "").replace(/\D/g, "");
  var end = (q.get("e") || "").slice(0, 160);
  var cidade = (q.get("c") || "").slice(0, 60);
  var nota = q.get("r"), aval = q.get("a");
  var preview = !!q.get("n") && q.get("p") !== "0";
  var em = cidade ? " em " + cidade : "";

  var P = {
    check: '<path d="M20 6 9 17l-5-5"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    pin: '<path d="M12 21s7-6.1 7-11.5A7 7 0 0 0 5 9.5C5 14.9 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    phone: '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    shield: '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    star: '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9L12 3Z"/>',
    arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
    award: '<circle cx="12" cy="9" r="6"/><path d="m8.5 14-1.5 7 5-3 5 3-1.5-7"/>',
    users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M21.5 20a6.5 6.5 0 0 0-4-6"/>',
    bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    tool: '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4 2.6-2.6Z"/>',
    car: '<path d="M4 16h16l-1.8-6A2 2 0 0 0 16.3 8.6H7.7a2 2 0 0 0-1.9 1.4L4 16Z"/><circle cx="7.5" cy="17" r="1.6"/><circle cx="16.5" cy="17" r="1.6"/>',
    drop: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/>',
    spark: '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    gem: '<path d="M6 3h12l3 6-9 12L3 9l3-6Z"/><path d="M3 9h18M9 3l3 18 3-18"/>',
    key: '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M14 9l2 2"/>',
    lock: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    gate: '<path d="M4 20V8l8-4 8 4v12"/><path d="M8 20v-8M12 20v-8M16 20v-8M4 12h16"/>',
    grid: '<rect x="4" y="4" width="16" height="16" rx="1"/><path d="M4 12h16M12 4v16"/>',
    stairs: '<path d="M4 20h4v-4h4v-4h4V8h4"/>',
    roof: '<path d="M3 11 12 4l9 7M5 10v10h14V10"/>',
    box: '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M12 3v18M9 10v4"/>',
    mirror: '<ellipse cx="12" cy="11" rx="6" ry="8"/><path d="M9 21h6"/>',
    window: '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M12 4v16M3 12h18"/>',
    door: '<rect x="6" y="3" width="12" height="18" rx="1"/><path d="M15 12h.01"/>',
    building: '<path d="M4 21V5l8-2v18M12 7l8 2v12M8 8v.01M8 12v.01M8 16v.01M16 12v.01M16 16v.01M2 21h20"/>',
    screen: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="m9 7 3 3-2 2 4 4"/>',
    mobile: '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
    battery: '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 11v2M7 10v4M11 10v4"/>',
    plug: '<path d="M9 2v6M15 2v6M7 8h10v4a5 5 0 0 1-10 0V8ZM12 17v5"/>',
    chip: '<rect x="6" y="6" width="12" height="12" rx="1"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    code: '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 4l-4 16"/>',
    home: '<path d="M3 11 12 4l9 7v9H3z"/><path d="M10 20v-5h4v5"/>',
    store: '<path d="M4 9h16l-1-5H5L4 9ZM5 9v11h14V9M9 20v-6h6v6"/>',
    safe: '<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5v1M7 20v1M17 20v1"/>',
    ruler: '<path d="m3 17 14-14 4 4L7 21z"/><path d="m7 13 2 2M10 10l2 2M13 7l2 2"/>',
    headset: '<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
    wa: '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/>',
    insta: '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
    fb: '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V9H6v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h2z"/>'
  };
  function ic(n) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (P[n] || P.check) + "</svg>";
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; });
  }
  function im(k, w) {
    var id = N.img[k] || k;
    return "https://images.unsplash.com/photo-" + id + "?auto=format&fit=crop&w=" + (w || 1200) + "&q=70";
  }
  function t(s) { return String(s).replace(/\{n\}/g, nome).replace(/\{c\}/g, cidade || "sua cidade"); }
  var waHref = "https://wa.me/" + wa + "?text=" + encodeURIComponent(t(N.waText));
  var telHref = wa ? "tel:+" + wa : "#contato";
  var telTxt = wa.length >= 12 ? "(" + wa.slice(2, 4) + ") " + wa.slice(4, wa.length - 4) + "-" + wa.slice(-4) : "Ligar agora";
  function bWa(label, cls) { return '<a class="btn btn-wa ' + (cls || "") + '" href="' + waHref + '" target="_blank" rel="noopener">' + ic("wa") + "<span>" + esc(label) + "</span></a>"; }
  function bTel(label, cls) { return '<a class="btn ' + (cls || "btn-ol") + ' tel" href="' + telHref + '">' + ic("phone") + "<span>" + esc(label || telTxt) + "</span></a>"; }

  /* theme */
  var th = V.theme, rs = document.documentElement.style;
  Object.keys(th).forEach(function (k) { rs.setProperty("--" + k, th[k]); });
  /* per-client font override (?f=) — heavier, "fuller" lettering */
  var FP = {
    poppins: { fonts: ["Poppins", "Poppins"], dw: "800", bw: "500", dl: "-.02em" },
    montserrat: { fonts: ["Montserrat", "Montserrat"], dw: "800", bw: "500", dl: "-.02em" },
    rubik: { fonts: ["Rubik", "Rubik"], dw: "800", bw: "500", dl: "-.01em" },
    russo: { fonts: ["Russo One", "Rubik"], dw: "400", bw: "500", dl: "0", axes: { "Russo One": "" } }
  };
  var fp = FP[q.get("f")];
  var fonts = fp ? fp.fonts : V.fonts;
  if (fp) { rs.setProperty("--dw", fp.dw); rs.setProperty("--bw", fp.bw); rs.setProperty("--dl", fp.dl); }
  rs.setProperty("--fd", "'" + fonts[0] + "'");
  rs.setProperty("--fb", "'" + fonts[1] + "'");
  var fl = document.createElement("link");
  fl.rel = "stylesheet";
  fl.href = "https://fonts.googleapis.com/css2?" + fonts.filter(function (f, i, a) { return a.indexOf(f) === i; }).map(function (f) {
    return "family=" + f.replace(/ /g, "+") + (fp ? (fp.axes && f in fp.axes ? fp.axes[f] : ":wght@400;500;600;700;800;900") : V.fontAxes && V.fontAxes[f] ? ":" + V.fontAxes[f] : ":wght@400;500;600;700;800");
  }).join("&") + "&display=swap";
  document.head.appendChild(fl);

  /* SEO */
  document.title = nome + " | " + N.title + em;
  var md = document.querySelector('meta[name="description"]');
  if (md) md.setAttribute("content", t(V.hero.lead).slice(0, 155) + (cidade ? " Atendimento em " + cidade + "." : ""));
  var ld = { "@context": "https://schema.org", "@type": N.schema, name: nome, description: t(V.hero.lead), image: im(V.hero.img, 1200), priceRange: "$$", areaServed: cidade || undefined,
    address: end || cidade ? { "@type": "PostalAddress", streetAddress: end || undefined, addressLocality: cidade || undefined, addressCountry: "BR" } : undefined,
    telephone: wa ? "+" + wa : undefined, url: location.origin + location.pathname,
    aggregateRating: nota && aval ? { "@type": "AggregateRating", ratingValue: nota, reviewCount: aval } : undefined };
  var sc = document.createElement("script"); sc.type = "application/ld+json"; sc.textContent = JSON.stringify(ld); document.head.appendChild(sc);

  /* sections */
  var lk = q.get("l");
  var logoSrc = lk && /^[a-z0-9-]{1,40}$/.test(lk) ? "/logos/" + lk + ".jpg" : null;
  function mark() { return logoSrc ? '<img class="lgi" src="' + logoSrc + '" alt="Logo ' + esc(nome) + '" width="52" height="52">' : '<span class="mk">' + ic(N.logo) + "</span>"; }
  if (logoSrc) { var fav = document.createElement("link"); fav.rel = "icon"; fav.href = logoSrc; document.head.appendChild(fav); }
  var S = {};
  var rib = preview ? '<div class="ribbon">Prévia gratuita do novo site da <b>' + esc(nome) + "</b>, feita sob medida para vocês</div>" : "";
  var navItems = [["servicos", "Serviços"], ["sobre", "Diferenciais"], ["trabalhos", "Trabalhos"], ["contato", "Contato"]];
  S.header = function () {
    var over = V.hero.layout !== "split";
    return '<header class="hdr' + (over ? " over" : " light-top") + '" id="hdr">' + rib + '<div class="wrap"><a class="logo" href="#topo">' + mark() + '<span class="nm">' + esc(nome) + "</span></a>" +
      '<nav class="nav">' + navItems.map(function (n) { return '<a href="#' + n[0] + '">' + n[1] + "</a>"; }).join("") + "</nav>" +
      '<div class="acts">' + (V.callFirst ? bTel(null, "btn-ac btn-sm") : "") + bWa("WhatsApp", "btn-sm") + "</div></div></header>";
  };
  S.hero = function () {
    var H = V.hero, L = H.layout;
    var proof = '<div class="proof">' + (nota ? '<div class="it"><b>' + esc(nota.replace(".", ",")) + '</b><span><span class="stars">★★★★★</span><br>' + (aval ? esc(aval) + " avaliações no Google" : "no Google") + "</span></div>" : "") +
      (H.proof || []).map(function (p) { return '<div class="it"><b>' + esc(p[0]) + "</b><span>" + esc(p[1]) + "</span></div>"; }).join("") + "</div>";
    var ctas = '<div class="ctas">' + (V.callFirst ? bTel("Ligar agora", "btn-ac") + bWa(H.cta) : bWa(H.cta) + (H.cta2 ? '<a class="btn btn-ol" href="#servicos">' + esc(H.cta2) + "</a>" : "")) + "</div>";
    var txt = '<div class="tx"><span class="eyb">' + esc(t(H.eyebrow)) + em.replace(/^ em /, " · ") + "</span><h1>" + t(H.h1) + '</h1><p class="lead">' + esc(t(H.lead)) + "</p>" + ctas + proof + "</div>";
    if (L === "split") {
      return '<section class="hero split" id="topo"><div class="wrap in">' + txt + '<div class="media rv-in"><img src="' + im(H.img, 1000) + '" alt="' + esc(N.title) + '" fetchpriority="high"><div class="float"><span class="ic">' + ic(H.badge[0]) + "</span><div><b>" + esc(H.badge[1]) + "</b><span>" + esc(H.badge[2]) + "</span></div></div></div></div></section>";
    }
    return '<section class="hero ' + L + (H.slant ? " slant" : "") + '" id="topo"><div class="bg"><img src="' + im(H.img, 1800) + '" alt="' + esc(N.title) + '" fetchpriority="high"></div><div class="wrap in">' + txt + "</div></section>";
  };
  S.trust = function () {
    return '<div class="tbar"><div class="wrap">' + V.trust.map(function (x) { return '<div class="it">' + ic(x[0]) + "<span>" + esc(t(x[1])) + "</span></div>"; }).join("") + "</div></div>";
  };
  function head(eyb, h2, p, center) {
    return '<div class="sh' + (center ? " c" : "") + ' rv-in"><div><span class="eyb ac">' + esc(eyb) + "</span><h2>" + t(h2) + "</h2>" + (p ? "<p>" + esc(t(p)) + "</p>" : "") + "</div></div>";
  }
  S.services = function (o) {
    var sv = V.services || N.services, st = V.svcStyle || "photo", body;
    if (st === "list") {
      body = '<div class="svl">' + sv.map(function (s, i) {
        return '<a class="row rv-in" href="' + waHref + '" target="_blank" rel="noopener"><span class="n">' + (i < 9 ? "0" : "") + (i + 1) + "</span><h3>" + esc(s.t) + "</h3><p>" + esc(s.d) + '</p><div class="th"><img loading="lazy" src="' + im(s.img, 400) + '" alt="' + esc(s.t) + '"></div></a>';
      }).join("") + "</div>";
    } else {
      body = '<div class="svc">' + sv.map(function (s) {
        var top = st === "photo" ? '<div class="ph"><img loading="lazy" src="' + im(s.img, 800) + '" alt="' + esc(s.t) + '"></div>' : "";
        var icn = st === "icon" ? '<div class="ic">' + ic(s.icon) + "</div>" : "";
        var pr = V.prices ? '<div class="price"><small>' + (s.price ? "a partir de" : "valor") + "</small><b>" + esc(s.price || "Sob consulta") + "</b></div>" : "";
        return '<div class="card rv-in">' + top + '<div class="bd">' + icn + "<h3>" + esc(s.t) + "</h3><p>" + esc(s.d) + "</p>" + pr + '<a class="lk" href="' + waHref + '" target="_blank" rel="noopener">' + esc(V.svcCta || "Pedir orçamento") + ic("arrow") + "</a></div></div>";
      }).join("") + "</div>";
    }
    return '<section class="s' + (o.alt ? " alt" : "") + '" id="servicos"><div class="wrap">' + head(V.svcEyb || "Serviços", V.svcTitle || N.svcTitle, V.svcText || N.svcText, o.center) + body + "</div></section>";
  };
  S.why = function (o) {
    return '<section class="s' + (o.dark ? " dark" : o.alt ? " alt" : "") + '" id="sobre"><div class="wrap">' + head("Diferenciais", V.whyTitle || "Por que escolher a {n}?", V.whyText || N.whyText, o.center) +
      '<div class="why">' + (V.why || N.why).map(function (w) { return '<div class="w rv-in"><div class="ic">' + ic(w[0]) + "</div><h3>" + esc(w[1]) + "</h3><p>" + esc(w[2]) + "</p></div>"; }).join("") + "</div></div></section>";
  };
  S.about = function (o) {
    var A = N.about;
    return '<section class="s' + (o.alt ? " alt" : "") + '" id="empresa"><div class="wrap about"><div class="pics rv-in"><img loading="lazy" src="' + im(A.imgs[0], 700) + '" alt=""><img loading="lazy" src="' + im(A.imgs[1], 700) + '" alt=""></div><div class="rv-in"><span class="eyb ac">Sobre nós</span><h2 class="disp" style="font-size:clamp(32px,4vw,50px);margin:14px 0 18px">' + t(A.title) + '</h2><p class="lg">' + esc(t(A.text)) + "</p><ul>" +
      A.points.map(function (p) { return "<li>" + ic("check") + "<span>" + esc(p) + "</span></li>"; }).join("") + "</ul>" + bWa("Falar com a gente") + "</div></div></section>";
  };
  S.gallery = function (o) {
    return '<section class="s' + (o.dark ? " dark" : o.alt ? " alt" : "") + '" id="trabalhos"><div class="wrap">' + head(V.galEyb || "Portfólio", V.galTitle || N.galTitle, null, o.center) + '<div class="gal">' +
      N.gallery.map(function (g) { return '<figure class="rv-in"><img loading="lazy" src="' + im(g[0], 900) + '" alt="' + esc(g[1]) + '"><figcaption>' + esc(g[1]) + "</figcaption></figure>"; }).join("") +
      '</div><p class="note">Fotos ilustrativas nesta prévia. No site final entram as fotos dos trabalhos da {n}.</p></div></section>'.replace("{n}", esc(nome));
  };
  S.ba = function (o) {
    var B = N.ba;
    var bImg = '<img class="bf" src="' + im(B.before || B.after, 1400) + '" alt="Antes"' + (B.filter ? ' style="filter:' + B.filter + '"' : "") + ">";
    return '<section class="s' + (o.alt ? " alt" : o.dark ? " dark" : "") + '" id="trabalhos"><div class="wrap">' + head("Antes e depois", B.title, B.text, true) +
      '<div class="ba rv-in" style="--p:50%"><img src="' + im(B.after, 1400) + '" alt="Depois">' + bImg + '<span class="ln"></span><span class="tg l">Antes</span><span class="tg r">Depois</span><input type="range" min="0" max="100" value="50" aria-label="Comparar antes e depois"></div><p class="note">Imagem ilustrativa.</p></div></section>';
  };
  S.brands = function (o) {
    return '<section class="s' + (o.alt ? " alt" : "") + '" style="padding:70px 0"><div class="wrap">' + head("Marcas atendidas", "Consertamos todas as principais marcas", null, true) + '<div class="brands rv-in">' + N.brands.map(function (b) { return "<span>" + esc(b) + "</span>"; }).join("") + "</div></div></section>";
  };
  S.steps = function (o) {
    return '<section class="s' + (o.alt ? " alt" : o.dark ? " dark" : "") + '"><div class="wrap">' + head("Como funciona", V.stepsTitle || "Orçamento simples e rápido", null, o.center) + '<div class="steps">' +
      N.steps.map(function (s) { return '<div class="st rv-in"><h3>' + esc(s[0]) + "</h3><p>" + esc(s[1]) + "</p></div>"; }).join("") + "</div></div></section>";
  };
  S.reviews = function (o) {
    var gq = "https://www.google.com/search?q=" + encodeURIComponent(nome + " " + cidade);
    var score = nota ? '<div class="big">' + esc(nota.replace(".", ",")) + '</div><div class="stars">★★★★★</div><p>' + (aval ? "Média de " + esc(aval) + " avaliações reais no Google." : "Avaliação média no Google.") + "</p>" : '<div class="big">★</div><p>Clientes satisfeitos são nossa melhor propaganda.</p>';
    return '<section class="s' + (o.alt ? " alt" : o.dark ? " dark" : "") + '"><div class="wrap">' + head("Avaliações", "O que os clientes dizem", null, o.center) + '<div class="rv"><div class="score rv-in">' + score + '<a class="btn btn-sm" href="' + gq + '" target="_blank" rel="noopener">Ver no Google' + ic("arrow") + '</a></div><div class="slots rv-in">' +
      [0, 1, 2].map(function () { return '<div class="slot"><span class="av"></span><div class="t"><div class="ln1"></div><div class="ln2"></div></div><span class="stars">★★★★★</span></div>'; }).join("") +
      '<p class="cap">Nesta prévia: no site final aparecem aqui as avaliações reais dos clientes da ' + esc(nome) + ", copiadas do Google.</p></div></div></div></section>";
  };
  S.contact = function (o) {
    var mapQ = encodeURIComponent((end ? end + ", " : nome + ", ") + cidade);
    var bairros = cidade ? '<div class="area"><span>' + esc(cidade) + "</span><span>Região metropolitana</span><span>Atendimento no local</span></div>" : "";
    return '<section class="s' + (o.alt ? " alt" : "") + '" id="contato"><div class="wrap">' + head("Contato", V.ctTitle || "Fale com a gente agora", V.ctText || "Respondemos rápido pelo WhatsApp. Faça seu orçamento sem compromisso.", false) +
      '<div class="ct"><div class="info rv-in"><h2>' + esc(nome) + "</h2>" +
      '<div class="row">' + ic("pin") + "<div><small>Endereço</small>" + (end ? esc(end) + (cidade ? " — " + esc(cidade) : "") : "Atendemos" + esc(em || " toda a região")) + "</div></div>" +
      '<div class="row">' + ic("phone") + '<div><small>Telefone / WhatsApp</small><a href="' + telHref + '">' + esc(telTxt) + "</a></div></div>" +
      '<div class="row">' + ic("clock") + "<div><small>Horário</small>" + esc(V.hours || N.hours) + "</div></div>" + bairros +
      '<div class="btns">' + bWa("Chamar no WhatsApp") + bTel(null, "btn-ol") + "</div></div>" +
      '<div class="map rv-in"><iframe loading="lazy" title="Mapa de localização" src="https://www.google.com/maps?q=' + mapQ + '&output=embed"></iframe></div></div></div></section>';
  };
  S.cta = function () {
    var C = V.cta || N.cta;
    return '<section class="cta"><div class="bg"><img loading="lazy" src="' + im(C.img, 1600) + '" alt=""></div><div class="wrap rv-in"><h2>' + t(C.h) + "</h2><p>" + esc(t(C.p)) + '</p><div class="ctas">' + bWa(C.btn || "Pedir orçamento no WhatsApp") + (V.callFirst ? bTel("Ligar agora", "btn-ol") : "") + "</div></div></section>";
  };
  S.footer = function () {
    var sv = (V.services || N.services).slice(0, 5);
    return '<footer class="ft"><div class="wrap"><div class="top"><div><a class="logo" href="#topo">' + mark() + '<span class="nm">' + esc(nome) + "</span></a><p>" + esc(N.title) + esc(em) + '.</p><div class="soc"><a href="#" aria-label="Instagram">' + ic("insta") + '</a><a href="#" aria-label="Facebook">' + ic("fb") + '</a><a href="' + waHref + '" aria-label="WhatsApp">' + ic("wa") + "</a></div></div>" +
      "<div><h4>Serviços</h4><ul>" + sv.map(function (s) { return '<li><a href="#servicos">' + esc(s.t) + "</a></li>"; }).join("") + "</ul></div>" +
      "<div><h4>Atendimento</h4><ul><li>" + esc(V.hours || N.hours) + '</li><li><a href="' + telHref + '">' + esc(telTxt) + "</a></li><li>" + (end ? esc(end) : esc(cidade || "")) + "</li></ul></div></div>" +
      '<div class="bot"><span>© ' + new Date().getFullYear() + " " + esc(nome) + ". Todos os direitos reservados.</span>" + (q.get("z") === "0" ? "<span>" + esc(N.title) + esc(em) + "</span>" : '<a class="zcred" href="https://zunmo.com.br/" target="_blank" rel="noopener" title="Zunmo: criação de sites para pequenos negócios">Site feito por <b>Zunmo</b> · criação de sites</a>') + "</div></div></footer>";
  };

  var html = S.header() + "<main>";
  V.sections.forEach(function (sx) {
    var parts = sx.split(":"), name = parts[0], o = {};
    (parts[1] || "").split(",").forEach(function (f) { if (f) o[f] = true; });
    html += S[name](o);
  });
  html += "</main>" + S.footer();
  html += '<a class="fab" href="' + waHref + '" target="_blank" rel="noopener" aria-label="Falar no WhatsApp">' + ic("wa") + "</a>";
  html += '<div class="mbar">' + bTel("Ligar", V.callFirst ? "btn-ac" : "btn-ol") + bWa("WhatsApp") + "</div>";
  document.body.classList.toggle("has-ribbon", preview);
  document.getElementById("app").innerHTML = html;

  /* behaviour */
  var hdr = document.getElementById("hdr");
  var onScroll = function () { hdr.classList.toggle("solid", window.scrollY > 40); };
  window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  document.querySelectorAll(".ba input").forEach(function (r) {
    r.addEventListener("input", function () { r.parentNode.style.setProperty("--p", r.value + "%"); });
  });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("on"); io.unobserve(e.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    document.querySelectorAll(".rv-in").forEach(function (el) { io.observe(el); });
  } else document.querySelectorAll(".rv-in").forEach(function (el) { el.classList.add("on"); });
})();
