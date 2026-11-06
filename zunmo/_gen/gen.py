# Gera as páginas do site Zunmo. Rode: python3 zunmo/_gen/gen.py
import json, os, sys, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("ZUNMO_SITE", "https://zunmo.com.br").rstrip("/")
WA = "5588992379758"
WA_FMT = "(88) 99237-9758"
HOJE = datetime.date.today().isoformat()
MODELOS = "https://previa-do-seu-site.vercel.app"

e = html.escape

# ---------- ícones (traço, 24px) ----------
def ic(name):
    P = {
     "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/></svg>',
     "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
     "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
     "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
     "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>',
     "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/></svg>',
     "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
     "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1 6.2L12 17.3 6.5 20.2l1-6.2L3 9.6l6.2-.9z"/></svg>',
     "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L4 12l8-8z"/></svg>',
     "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
     "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
     "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
     "img": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/></svg>',
     "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15 9-6 6M9 9l6 6"/></svg>',
     "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    }
    return P[name]

# ---------- capitais ----------
CAP = [
 # slug, cidade, UF, estado, região, bairros
 ("rio-branco","Rio Branco","AC","Acre","Norte",["Centro","Bosque","Estação Experimental"]),
 ("maceio","Maceió","AL","Alagoas","Nordeste",["Ponta Verde","Pajuçara","Jatiúca"]),
 ("macapa","Macapá","AP","Amapá","Norte",["Centro","Trem","Buritizal"]),
 ("manaus","Manaus","AM","Amazonas","Norte",["Adrianópolis","Centro","Cidade Nova"]),
 ("salvador","Salvador","BA","Bahia","Nordeste",["Barra","Pituba","Rio Vermelho"]),
 ("fortaleza","Fortaleza","CE","Ceará","Nordeste",["Aldeota","Meireles","Messejana"]),
 ("brasilia","Brasília","DF","Distrito Federal","Centro-Oeste",["Asa Sul","Asa Norte","Taguatinga"]),
 ("vitoria","Vitória","ES","Espírito Santo","Sudeste",["Praia do Canto","Jardim Camburi","Centro"]),
 ("goiania","Goiânia","GO","Goiás","Centro-Oeste",["Setor Bueno","Setor Marista","Setor Oeste"]),
 ("sao-luis","São Luís","MA","Maranhão","Nordeste",["Renascença","Cohama","Calhau"]),
 ("cuiaba","Cuiabá","MT","Mato Grosso","Centro-Oeste",["Centro","Goiabeiras","CPA"]),
 ("campo-grande","Campo Grande","MS","Mato Grosso do Sul","Centro-Oeste",["Centro","Jardim dos Estados","Tiradentes"]),
 ("belo-horizonte","Belo Horizonte","MG","Minas Gerais","Sudeste",["Savassi","Pampulha","Centro"]),
 ("belem","Belém","PA","Pará","Norte",["Nazaré","Umarizal","Marco"]),
 ("joao-pessoa","João Pessoa","PB","Paraíba","Nordeste",["Manaíra","Tambaú","Bancários"]),
 ("curitiba","Curitiba","PR","Paraná","Sul",["Batel","Água Verde","Centro"]),
 ("recife","Recife","PE","Pernambuco","Nordeste",["Boa Viagem","Casa Forte","Graças"]),
 ("teresina","Teresina","PI","Piauí","Nordeste",["Jóquei","Fátima","Centro"]),
 ("rio-de-janeiro","Rio de Janeiro","RJ","Rio de Janeiro","Sudeste",["Copacabana","Tijuca","Barra da Tijuca"]),
 ("natal","Natal","RN","Rio Grande do Norte","Nordeste",["Ponta Negra","Lagoa Nova","Tirol"]),
 ("porto-alegre","Porto Alegre","RS","Rio Grande do Sul","Sul",["Moinhos de Vento","Menino Deus","Cidade Baixa"]),
 ("porto-velho","Porto Velho","RO","Rondônia","Norte",["Centro","Olaria","Embratel"]),
 ("boa-vista","Boa Vista","RR","Roraima","Norte",["Centro","Caçari","São Francisco"]),
 ("florianopolis","Florianópolis","SC","Santa Catarina","Sul",["Centro","Trindade","Ingleses"]),
 ("sao-paulo","São Paulo","SP","São Paulo","Sudeste",["Pinheiros","Mooca","Santana"]),
 ("aracaju","Aracaju","SE","Sergipe","Nordeste",["Atalaia","Jardins","Grageru"]),
 ("palmas","Palmas","TO","Tocantins","Norte",["Plano Diretor Sul","Plano Diretor Norte","Taquaralto"]),
]

NICHOS = [
 ("Lava jatos e estética automotiva","Quem procura lavagem perto de casa decide em minutos e chama quem aparece primeiro."),
 ("Chaveiros","O cliente está com pressa e liga para o primeiro número confiável que encontra."),
 ("Vidraçarias","O cliente quer ver trabalhos prontos antes de pedir orçamento."),
 ("Serralherias","Portão e grade são compra cara, e o cliente pesquisa antes de chamar."),
 ("Assistências técnicas de celular","Quem quebrou a tela quer saber se você conserta o modelo dele e em quanto tempo."),
 ("Salões e barbearias","A agenda enche quando o cliente acha fácil seus horários e seu WhatsApp."),
 ("Oficinas mecânicas","Confiança é tudo, e um site com fotos e avaliações passa isso."),
 ("Clínicas e consultórios","O paciente compara antes de marcar e quer endereço e contato claros."),
 ("Restaurantes e lanchonetes","Cardápio, horário e pedido pelo WhatsApp, tudo em um só lugar."),
 ("Pet shops","Banho, tosa e produtos, com agendamento direto pelo WhatsApp."),
]

REG = {
 "Norte": "No Norte, muita gente ainda descobre comércio local pelo boca a boca e pelo Instagram. Quem aparece bem no Google sai na frente, porque a concorrência online ainda é pequena.",
 "Nordeste": "No Nordeste, o WhatsApp é o canal principal de venda do pequeno negócio. Um site que leva o cliente direto para a conversa encurta o caminho entre a busca e o orçamento.",
 "Centro-Oeste": "No Centro-Oeste, as cidades cresceram rápido e muita gente busca serviço pelo celular, sem conhecer o bairro. Estar no Google com endereço e mapa faz diferença.",
 "Sudeste": "No Sudeste, a concorrência no Google é grande. Um site rápido, com suas avaliações e o botão do WhatsApp à vista, ajuda a ganhar o clique de quem está comparando opções.",
 "Sul": "No Sul, o cliente costuma pesquisar com calma e comparar antes de chamar. Um site organizado, com fotos e avaliações, passa a confiança que ele procura.",
}

EXEMPLOS = [
 ("lava-jato",1,"Brilho Lava Jato","Fortaleza","Lava jato","Visual premium, com antes e depois"),
 ("chaveiro",3,"Chaveiro Central","Recife","Chaveiro","Botão de ligação sempre à vista"),
 ("vidracaria",2,"Cristal Vidros","Porto Alegre","Vidraçaria","Galeria de projetos e orçamento"),
 ("assistencia-celular",1,"Conecta Cell","Salvador","Assistência técnica","Marcas atendidas e prazos"),
 ("serralheria",2,"Forte Serralheria","Belo Horizonte","Serralheria","Serviços sob medida e contato rápido"),
]
FAQ = [
 ("Preciso pagar para ver a prévia?","Não. Você manda o nome do negócio e o WhatsApp, a gente monta uma prévia de como o seu site vai ficar e manda para você. Só paga se gostar e quiser seguir."),
 ("Em quanto tempo o site fica pronto?","A prévia sai em até 24 horas úteis. Depois que você aprova e manda fotos e informações, o site é publicado em até 7 dias."),
 ("Meu site vai aparecer no Google?","O site é entregue pronto para o Google: rápido, adaptado ao celular, com título, descrição e dados estruturados. A posição na busca depende também da concorrência e do tempo, então ninguém sério pode garantir primeiro lugar. No plano Completo também ajudamos a configurar o Perfil da Empresa no Google, que é o que aparece no mapa."),
 ("Vocês atendem a minha cidade?","Sim. O atendimento é todo online, pelo WhatsApp, e atendemos negócios de todas as capitais e também do interior."),
 ("Preciso ter domínio próprio?","Não é obrigatório. O site funciona em um endereço nosso. Se quiser um endereço próprio, como seunegocio.com.br, ele custa cerca de R$ 40 por ano no registro.br e ajudamos a configurar."),
 ("Tem mensalidade?","Não. O valor é pago uma vez. Os ajustes são grátis no começo (1 mês no Essencial, 4 meses nos outros planos), e trocar telefone ou incluir fotos continua grátis depois disso."),
 ("Como funciona o pagamento?","Combinamos pelo WhatsApp depois que você aprova a prévia. Aceitamos Pix."),
 ("E se eu quiser mudar alguma coisa depois?","No período de ajustes do seu plano (1 mês no Essencial, 4 meses nos outros), os ajustes são grátis. Troca de telefone e novas fotos são grátis para sempre. Mudanças maiores combinamos antes, sem surpresa."),
]
def faq(items):
    return '<div class="faq">' + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in items) + '</div>'
def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

ORG = {"@context":"https://schema.org","@type":"ProfessionalService","@id":SITE+"/#empresa","name":"Zunmo",
 "description":"Criação de sites e landing pages para pequenos negócios, com botão de WhatsApp e prontos para o Google.",
 "url":SITE+"/","logo":SITE+"/assets/icon-512.png","image":SITE+"/assets/og.png","telephone":"+"+WA,
 "priceRange":"R$ 250 – R$ 450","areaServed":[{"@type":"City","name":c[1]} for c in CAP]+[{"@type":"Country","name":"Brasil"}],
 "makesOffer":[{"@type":"Offer","name":"Site Essencial","price":"250","priceCurrency":"BRL"},{"@type":"Offer","name":"Site Profissional","price":"300","priceCurrency":"BRL"},{"@type":"Offer","name":"Site Completo","price":"450","priceCurrency":"BRL"}]}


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

def main():
    os.makedirs(os.path.join(ROOT, "criacao-de-site"), exist_ok=True)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf8").write(home())
    for i, c in enumerate(CAP):
        open(os.path.join(ROOT, "criacao-de-site", c[0] + ".html"), "w", encoding="utf8").write(cidade(c, i))
    urls = [(SITE + "/", "1.0")] + [(f"{SITE}/criacao-de-site/{c[0]}", "0.8") for c in CAP]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>{HOJE}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /fila\n\nSitemap: {SITE}/sitemap.xml\n")
    print("ok", len(CAP) + 1, "páginas, site =", SITE)

main()

