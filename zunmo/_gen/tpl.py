
# ---------- partes comuns (visual 2026: claro, dois tons, pílula preta) ----------
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">'

def ck():
    return f'<span class="ck">{ic("check")}</span>'

def head(title, desc, path, extra_ld):
    url = SITE + path
    ld = "".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in extra_ld)
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#FCFCFC">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Zunmo">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/z.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/icon-180.png">
{FONTS}
<link rel="stylesheet" href="/assets/z.css">
{ld}
</head>
<body>'''

def header():
    return '''<header class="hd"><div class="c">
<a class="logo" href="/" aria-label="Zunmo, página inicial"><img src="/assets/z.svg" alt="" width="32" height="32"><b>Zunmo</b></a>
<nav class="nav" aria-label="Principal"><a href="/#como-funciona">Como funciona</a><a href="/#exemplos">Exemplos</a><a href="/#planos">Planos</a><a href="/#duvidas">Dúvidas</a><a class="btn btn-p" href="#previa">Prévia grátis</a></nav>
</div></header>'''

def footer():
    cid = "".join(f'<li><a href="/criacao-de-site/{c[0]}">{e(c[1])}</a></li>' for c in CAP if c[0] in ("sao-paulo","rio-de-janeiro","belo-horizonte","salvador","fortaleza","recife","brasilia","curitiba","porto-alegre","manaus"))
    return f'''<footer class="ft"><div class="c">
<div><a class="logo" href="/"><img src="/assets/z.svg" alt="" width="32" height="32"><b>Zunmo</b></a>
<p>Sites para pequenos negócios, com botão de WhatsApp e prontos para o Google. Atendimento 100% online para todo o Brasil.</p></div>
<div><h4>Fale com a gente</h4><ul><li><a href="#" data-wa>WhatsApp {WA_FMT}</a></li><li><a href="#previa">Pedir prévia grátis</a></li><li><a href="/#planos">Planos e preços</a></li></ul></div>
<div><h4>Cidades</h4><ul>{cid}<li><a href="/#cidades">Todas as capitais</a></li></ul></div>
<div class="cp">© {datetime.date.today().year} Zunmo · Criação de sites para pequenos negócios</div>
</div></footer>
<a class="wa-f" href="#" data-wa aria-label="Falar no WhatsApp">{ic("wa")}</a>
<script src="/assets/z.js" defer></script>
</body></html>'''

def form(cidade=None):
    opts = "".join(f'<option value="{e(c[1])} - {c[2]}"{" selected" if cidade==c[1] else ""}>{e(c[1])} ({c[2]})</option>' for c in sorted(CAP, key=lambda x: x[1]))
    return f'''<form class="lead" novalidate>
<div class="cx">
<h3>Peça sua prévia grátis</h3>
<p>Leva 30 segundos. Você recebe a prévia no WhatsApp e só paga se gostar.</p>
<div class="duas"><div class="campo"><label for="f-nome">Seu nome</label><input id="f-nome" name="nome" autocomplete="given-name" required></div>
<div class="campo"><label for="f-neg">Nome do negócio</label><input id="f-neg" name="negocio" autocomplete="organization" required></div></div>
<div class="duas"><div class="campo"><label for="f-whats">WhatsApp com DDD</label><input id="f-whats" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="(00) 00000-0000" required></div>
<div class="campo"><label for="f-cid">Cidade</label><select id="f-cid" name="cidade" required><option value="">Escolha</option>{opts}<option value="Outra cidade">Outra cidade</option></select></div></div>
<div class="campo"><label for="f-site">Já tem site?</label><select id="f-site" name="site"><option>Não tenho</option><option>Tenho, mas quero um novo</option><option>Só tenho Instagram</option></select></div>
<input class="hp" name="empresa_site" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn btn-p" type="submit">Quero minha prévia grátis {ic("arrow")}</button>
<div class="erro" role="alert"></div>
<small>Seus dados são usados só para falar com você sobre o site.</small>
</div>
<div class="ok" role="status">{ck()}<h3>Recebido!</h3><p style="margin:6px 0 18px">Abrindo o WhatsApp para você falar com a gente…</p><a class="btn btn-p" href="#">{ic("wa")} Abrir WhatsApp</a></div>
</form>'''

def li(b, t):
    return f'<li>{ck()}<span><b>{e(b)}</b> {e(t)}</span></li>'

PLANOS = f'''<div class="planos">
<div class="plano"><h3>Essencial</h3><p class="pd">Para sair do zero e ter seu negócio no Google.</p>
<div class="pr"><small>R$</small>250</div><div class="pg">pagamento único</div>
<ul>{li("Site de uma página,","feito para o celular")}{li("WhatsApp e ligação","em um toque")}{li("Serviços, endereço","e mapa")}{li("No ar em até 7 dias","após receber suas informações")}{li("1 mês","de ajustes grátis")}</ul>
<a class="btn btn-o" href="#previa">Começar pela prévia</a></div>
<div class="plano top beam"><div class="fundo mesh"><div class="cor"></div></div><span class="selo">Mais escolhido</span><h3>Profissional</h3><p class="pd">Para passar confiança e transformar visita em conversa.</p>
<div class="pr"><small>R$</small>300</div><div class="pg">pagamento único</div>
<ul>{li("Tudo do Essencial","")}{li("Sua nota do Google","em destaque")}{li("Sobre o negócio","e diferenciais")}{li("Até 6 fotos","do seu trabalho")}{li("4 meses","de ajustes grátis")}</ul>
<a class="btn btn-w" href="#previa">Quero a prévia grátis</a></div>
<div class="plano"><h3>Completo</h3><p class="pd">Para aparecer melhor no Google e mostrar todo o trabalho.</p>
<div class="pr"><small>R$</small>450</div><div class="pg">pagamento único</div>
<ul>{li("Tudo do Profissional","")}{li("Galeria completa","e antes e depois")}{li("Perguntas frequentes","no site")}{li("Preparação para o Google:","título, descrição e dados")}{li("Domínio e Perfil da Empresa","configurados com você")}{li("Prioridade na entrega","e 4 meses de ajustes")}</ul>
<a class="btn btn-o" href="#previa">Começar pela prévia</a></div>
</div>
<p class="obs">Troca de telefone e inclusão de fotos são grátis para sempre, em todos os planos. Domínio próprio (.com.br) é opcional e custa cerca de R$ 40 por ano, pago direto no registro.br.</p>'''

def url_modelo(s, v, n, c, extra=None):
    import urllib.parse as up
    d = {"v": v, "n": n, "w": WA, "c": c, "r": "4.9", "a": "87", "p": "0"}
    if extra: d.update(extra)
    return f"{MODELOS}/{s}?" + up.urlencode(d, quote_via=up.quote)

def exemplos():
    out = []
    for s, v, n, c, tipo, frase in EXEMPLOS:
        u = url_modelo(s, v, n, c)
        out.append(f'<div class="fone"><div class="tela"><iframe src="{e(u)}" title="Exemplo de site para {e(tipo.lower())}" loading="lazy" tabindex="-1"></iframe><a href="{e(u)}" target="_blank" rel="noopener" aria-label="Abrir exemplo de {e(tipo.lower())}"></a></div><h3>{e(tipo)}</h3><p>{e(frase)} · <a href="{e(u)}" target="_blank" rel="noopener">abrir</a></p></div>')
    return '<div class="ex">' + "".join(out) + '</div>'

INCLUI = [
 ("Botão de WhatsApp","fixo na tela, com mensagem pronta."),
 ("Pronto para o Google:","título, descrição e dados certos."),
 ("Feito para o celular,","onde está quase todo cliente."),
 ("Rápido de abrir.","Ninguém espera site lento."),
 ("Mapa e endereço","para o cliente chegar sem se perder."),
 ("Suas avaliações","do Google trabalhando por você."),
 ("Fotos do seu trabalho,","com galeria e antes e depois."),
 ("Ajustes inclusos","no começo, sem surpresa depois."),
]
def inclui():
    return '<ul class="lista">' + "".join(li(b, t) for b, t in INCLUI) + '</ul>'

def palco(nome_ex, cidade_ex, busca):
    u = url_modelo("lava-jato", 1, nome_ex, cidade_ex)
    return f'''<div class="palco" aria-hidden="true"><div class="stage" id="stage">
<div class="card-f gres"><div class="busca">{ic("search")}{e(busca)}</div>
<div class="res"><small>{e(nome_ex.lower().replace(" ",""))}.com.br</small><b>{e(nome_ex)} · {e(cidade_ex)}</b><div class="st"><i>★★★★★</i> 4,9 · 87 avaliações · Aberto agora</div></div>
<div class="res dim"><small>outro-site.com.br</small><b>Outro lava jato da região</b><div class="st">Sem avaliações</div></div></div>
<div class="fone-h"><div class="tela"><iframe src="{e(u)}" title="Exemplo de site" tabindex="-1" loading="eager"></iframe></div></div>
<div class="card-f chat"><div class="top"><span class="av">{ic("wa")}</span><span><b>{e(nome_ex)}</b><small>online</small></span></div>
<div class="msgs"><span class="tag-site">Veio pelo site</span>
<div class="bal in">Oi! Achei vocês no Google. Fazem polimento hoje?<small>14:02</small></div>
<div class="bal out">Fazemos sim! Tenho horário às 15h 😉<small>14:03</small></div>
<div class="bal in">Fechado, tô indo!<small>14:03</small></div></div></div>
</div></div>'''

GARANTIAS = f'''<section class="garantias"><div class="c">
<div>{ck()}<p><b>Prévia grátis</b>você vê antes de pagar</p></div>
<div>{ck()}<p><b>No ar em até 7 dias</b>depois da aprovação</p></div>
<div>{ck()}<p><b>Direto no WhatsApp</b>sem formulário complicado</p></div>
<div>{ck()}<p><b>Sem mensalidade</b>pagamento único</p></div>
</div></section>'''

def provas(cidade_txt="perto de mim"):
    return f'''<div class="provas">
<div class="card"><div class="vis"><div class="busca">{ic("search")}chaveiro {e(cidade_txt)}</div>
<div class="res"><b>Seu Negócio · site oficial</b>Aberto agora · chame no WhatsApp</div><div class="res dim"><b>Concorrente sem site</b>Só no mapa</div></div>
<h3>Apareça na busca</h3><p>Com serviços, cidade e bairro bem claros, o site ajuda o Google a mostrar você para quem já está procurando.</p></div>
<div class="card"><div class="vis"><div class="nota">4,9</div><div class="estrelas">★★★★★</div><small>suas avaliações do Google em destaque</small></div>
<h3>Passe confiança</h3><p>Fotos do trabalho, avaliações reais e endereço claro fazem o cliente escolher você antes de perguntar preço.</p></div>
<div class="card"><div class="vis"><div class="bal in">Oi! Vi o site de vocês. Fazem orçamento hoje?</div><div class="bal out">Fazemos sim! Me manda uma foto 👍</div></div>
<h3>Receba no WhatsApp</h3><p>Um toque e o cliente cai na sua conversa com a mensagem pronta. Sem formulário perdido.</p></div>
</div>'''

def passos(cidade=None):
    onde = f" em {e(cidade)}" if cidade else ""
    return f'''<div class="passos">
<div class="passo"><h3>Peça a prévia</h3><p>Mande o nome do negócio{onde} e o WhatsApp, pelo formulário ou direto na conversa.</p><small>30 segundos</small></div>
<div class="passo"><h3>Veja o site pronto</h3><p>Montamos a prévia com o nome e os serviços do seu negócio e mandamos o link para você abrir no celular.</p><small>em até 24 horas úteis</small></div>
<div class="passo"><h3>Aprove e publique</h3><p>Você escolhe o plano, manda fotos e ajustes, e o site vai para o ar com seu WhatsApp e seu endereço.</p><small>em até 7 dias</small></div>
</div>'''

def cidades_links():
    return '<div class="cid">' + "".join(f'<a href="/criacao-de-site/{c[0]}">{e(c[1])}</a>' for c in sorted(CAP, key=lambda x: x[1])) + '</div>'

def chamada(titulo_a, titulo_b, cidade=None):
    return f'''<div class="cta-w" id="previa"><section class="cta mesh"><div class="cor"></div><div class="c">
<div><span class="eyebrow">Prévia grátis</span><h2 class="t2">{titulo_a} <span>{titulo_b}</span></h2>
<p class="sub">Preencha e a gente te chama no WhatsApp com a prévia pronta. Você só paga se gostar.</p>
<ul><li>{ck()}Prévia em até 24 horas úteis</li><li>{ck()}A partir de R$ 250, sem mensalidade</li><li>{ck()}<span>Prefere conversar? <a href="#" data-wa>Chame no WhatsApp</a></span></li></ul></div>
{form(cidade)}
</div></section></div>'''

def hero(eyebrow_html, h1_a, h1_b, sub_html, wa_msg=None, bc=""):
    wa = f' data-wa="{e(wa_msg)}"' if wa_msg else " data-wa"
    return f'''<div class="hero-w"><section class="hero mesh vivo"><div class="cor"></div><div class="c">
{bc}<span class="eyebrow">{eyebrow_html}</span>
<h1 class="t1">{h1_a} <span>{h1_b}</span></h1>
<p class="sub">{sub_html}</p>
<div class="ctas"><a class="btn btn-w" href="#previa">Quero minha prévia grátis {ic("arrow")}</a><a class="btn btn-g" href="#"{wa}><span class="wa-ic">{ic("wa")}</span> Falar no WhatsApp</a></div>
</div>'''

# ---------- home ----------
def home():
    title = "Zunmo | Criação de sites para pequenos negócios a partir de R$ 250"
    desc = "Site profissional com botão de WhatsApp e pronto para o Google, a partir de R$ 250. Veja uma prévia grátis antes de pagar. Atendemos todas as capitais do Brasil."
    s = head(title, desc, "/", [ORG, faq_ld(FAQ), {"@context":"https://schema.org","@type":"WebSite","name":"Zunmo","url":SITE+"/","inLanguage":"pt-BR"}])
    s += header()
    s += "<main>"
    s += hero("Sites para negócios locais", "Apareça no Google", "e receba clientes no WhatsApp.",
              'Criamos o site do seu negócio e você vê a prévia antes de pagar. A partir de <b>R$ 250</b>, sem mensalidade.')
    s += palco("Brilho Lava Jato", "Fortaleza", "lava jato perto de mim") + "</section></div>"
    s += GARANTIAS
    s += f'''
<section class="sec"><div class="c">
<div class="cab"><span class="eyebrow">Por que ter um site</span><h2 class="t2">Seja encontrado. <span>Quem não acha você chama o concorrente.</span></h2>
<p class="sub">Seu cliente pesquisa no celular, compara duas ou três opções e manda mensagem para quem passa mais confiança.</p></div>
{provas()}
</div></section>

<section class="sec" id="como-funciona"><div class="c">
<div class="cab"><span class="eyebrow">Como funciona</span><h2 class="t2">Veja o site pronto. <span>Pague só se gostar.</span></h2>
<p class="sub">Sem reunião e sem contrato longo. Tudo pelo WhatsApp.</p></div>
{passos()}
</div></section>

<section class="sec" id="exemplos"><div class="c">
<div class="cab"><span class="eyebrow">Exemplos</span><h2 class="t2">Modelos de verdade. <span>Toque para ver funcionando.</span></h2>
<p class="sub">Cada negócio ganha cores, textos e fotos próprios.</p></div>
{exemplos()}
</div></section>

<section class="sec"><div class="c dois">
<div><span class="eyebrow">O que vem no site</span><h2 class="t2">Tudo o que você precisa. <span>Nada para você cuidar.</span></h2>
<p class="sub">A gente entrega pronto e faz os ajustes. Você só atende os clientes.</p></div>
{inclui()}
</div></section>

<section class="sec" id="planos"><div class="c">
<div class="cab center"><span class="eyebrow">Planos</span><h2 class="t2">Escolha depois da prévia. <span>Pague uma vez só.</span></h2>
<p class="sub">Sem mensalidade e sem fidelidade.</p></div>
{PLANOS}
</div></section>

<section class="sec" id="cidades"><div class="c">
<div class="cab"><span class="eyebrow">Onde atendemos</span><h2 class="t2">Todas as capitais. <span>Atendimento 100% online.</span></h2>
<p class="sub">Escolha sua cidade para ver como funciona aí.</p></div>
{cidades_links()}
</div></section>

<section class="sec" id="duvidas"><div class="c">
<div class="cab center"><span class="eyebrow">Dúvidas</span><h2 class="t2">Perguntas frequentes. <span>Respostas diretas.</span></h2></div>
{faq(FAQ)}
</div></section>
'''
    s += chamada("Veja seu site pronto.", "Sem pagar nada.")
    s += "</main>" + footer()
    return s

# ---------- cidade ----------
def cidade(c, i):
    slug, nome, uf, estado, reg, bairros = c
    ns = [NICHOS[(i + k) % len(NICHOS)] for k in (0, 3, 6)]
    title = f"Criação de site em {nome} ({uf}) a partir de R$ 250 | Zunmo"
    desc = f"Site profissional para negócios de {nome}, com botão de WhatsApp, mapa e avaliações do Google. Prévia grátis em até 24h e sem mensalidade. Atendimento online."
    prep = 'do' if estado in ('Acre','Amapá','Amazonas','Ceará','Distrito Federal','Espírito Santo','Maranhão','Mato Grosso','Mato Grosso do Sul','Pará','Paraná','Piauí','Rio de Janeiro','Rio Grande do Norte','Rio Grande do Sul','Tocantins') else 'de' if estado in ('Alagoas','Rondônia','Roraima','Santa Catarina','São Paulo','Sergipe','Goiás','Minas Gerais','Pernambuco') else 'da'
    faq_c = [
      (f"Vocês atendem negócios de {nome}?", f"Sim. Atendemos negócios de {nome} e de todo o estado {prep} {estado}. O atendimento é todo online, pelo WhatsApp, então não precisa marcar reunião."),
      (f"Quanto custa um site para empresa em {nome}?", "Os planos custam R$ 250 (Essencial), R$ 300 (Profissional) e R$ 450 (Completo), pagos uma vez só. Não tem mensalidade."),
      ("O site coloca meu endereço e o mapa?", f"Sim. O site mostra o endereço do seu negócio em {nome} com o mapa, para o cliente chegar sem se perder, além do botão de ligação e do WhatsApp."),
      FAQ[0], FAQ[2],
    ]
    svc = {"@context":"https://schema.org","@type":"Service","name":f"Criação de site em {nome}","serviceType":"Criação de sites","provider":{"@id":SITE+"/#empresa"},
           "areaServed":{"@type":"City","name":nome,"containedInPlace":{"@type":"State","name":estado}},
           "offers":[{"@type":"Offer","price":"250","priceCurrency":"BRL","name":"Site Essencial"},{"@type":"Offer","price":"300","priceCurrency":"BRL","name":"Site Profissional"},{"@type":"Offer","price":"450","priceCurrency":"BRL","name":"Site Completo"}]}
    bcld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Zunmo","item":SITE+"/"},{"@type":"ListItem","position":2,"name":f"Criação de site em {nome}","item":f"{SITE}/criacao-de-site/{slug}"}]}
    s = head(title, desc, f"/criacao-de-site/{slug}", [ORG, svc, bcld, faq_ld(faq_c)])
    s += header()
    wa_msg = f"Oi! Tenho um negócio em {nome} e quero a prévia grátis do meu site."
    vizinhas = [x for x in CAP if x[4] == reg and x[0] != slug][:4]
    s += "<main>"
    s += hero(f"Atendemos {e(nome)} · {uf}", f"Criação de site em {e(nome)}", "para receber clientes no WhatsApp.",
              f'Sites simples e rápidos para negócios de {e(nome)}, com seu endereço no mapa e suas avaliações do Google. Prévia grátis e a partir de <b>R$ 250</b>.',
              wa_msg, f'<nav class="bc" aria-label="Você está em"><a href="/">Zunmo</a> › Criação de site em {e(nome)}</nav>')
    s += palco("Brilho Lava Jato", nome, f"lava jato em {nome.lower()}") + "</section></div>"
    s += GARANTIAS
    nichos_html = "".join(f'<div class="card"><h3 style="margin-top:0">{e(n[0])}</h3><p>{e(n[1])}</p></div>' for n in ns)
    s += f'''
<section class="sec"><div class="c dois">
<div><span class="eyebrow">{e(nome)} · {e(estado)}</span><h2 class="t2">Esteja no Google. <span>Seja achado em {e(nome)}.</span></h2>
<div class="bairros">{"".join(f"<span>{e(b)}</span>" for b in bairros)}<span>e toda a cidade</span></div></div>
<div class="txt"><p>{e(REG[reg])}</p>
<p>Não importa o bairro ({e(bairros[0])}, {e(bairros[1])}, {e(bairros[2])} ou qualquer outro de {e(nome)}): o site deixa claro onde você está, o que você faz e como falar com você. O cliente vê a nota do Google, confere o mapa e chama no WhatsApp em um toque.</p>
<p>Você não precisa ir a lugar nenhum: a gente monta a prévia, manda pelo WhatsApp e só publica depois que você aprovar.</p></div>
</div></section>

<section class="sec"><div class="c">
<div class="cab"><span class="eyebrow">Por que ter um site</span><h2 class="t2">Seja encontrado. <span>Quem não acha você chama o concorrente.</span></h2></div>
{provas("em " + nome.lower())}
</div></section>

<section class="sec"><div class="c">
<div class="cab"><span class="eyebrow">Para quem é</span><h2 class="t2">Feito para o comércio local. <span>Do lava jato à clínica.</span></h2>
<p class="sub">Qualquer negócio de {e(nome)} pode ter o seu. Estes são alguns que mais sentem a diferença.</p></div>
<div class="provas">{nichos_html}</div>
</div></section>

<section class="sec" id="como-funciona"><div class="c">
<div class="cab"><span class="eyebrow">Como funciona</span><h2 class="t2">Veja o site pronto. <span>Pague só se gostar.</span></h2></div>
{passos(nome)}
</div></section>

<section class="sec" id="exemplos"><div class="c">
<div class="cab"><span class="eyebrow">Exemplos</span><h2 class="t2">Modelos de verdade. <span>Toque para ver funcionando.</span></h2></div>
{exemplos()}
</div></section>

<section class="sec" id="planos"><div class="c">
<div class="cab center"><span class="eyebrow">Planos</span><h2 class="t2">Quanto custa um site em {e(nome)}. <span>O mesmo preço para todo o Brasil.</span></h2></div>
{PLANOS}
</div></section>

<section class="sec" id="duvidas"><div class="c">
<div class="cab center"><span class="eyebrow">Dúvidas</span><h2 class="t2">Perguntas de {e(nome)}. <span>Respostas diretas.</span></h2></div>
{faq(faq_c)}
</div></section>

<section class="sec"><div class="c">
<div class="cab"><span class="eyebrow">Também atendemos</span><h2 class="t2" style="font-size:clamp(28px,3vw,36px)">Outras capitais. <span>Região {e(reg)}.</span></h2></div>
<div class="cid">{"".join(f'<a href="/criacao-de-site/{v[0]}">Criação de site em {e(v[1])}</a>' for v in vizinhas)}<a href="/#cidades">Todas as capitais</a></div>
</div></section>
'''
    s += chamada(f"Peça a prévia do seu site em {e(nome)}.", "Grátis.", nome)
    s += "</main>" + footer()
    return s
