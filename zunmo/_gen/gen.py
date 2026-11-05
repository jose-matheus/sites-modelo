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

# ---------- partes comuns ----------
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@700&family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">'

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
<meta name="theme-color" content="#0B0B1A">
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

def header(cta_href="#previa"):
    return f'''<header class="hd"><div class="c">
<a class="logo" href="/" aria-label="Zunmo, página inicial"><img src="/assets/z.svg" alt="" width="34" height="34"><b>Zunmo</b></a>
<nav class="nav" aria-label="Principal"><a href="/#como-funciona">Como funciona</a><a href="/#exemplos">Exemplos</a><a href="/#planos">Planos</a><a href="/#duvidas">Dúvidas</a><a class="btn btn-p" href="{cta_href}">Prévia grátis</a></nav>
</div></header>'''

def footer():
    cid = "".join(f'<li><a href="/criacao-de-site/{c[0]}">{e(c[1])}</a></li>' for c in CAP if c[0] in ("sao-paulo","rio-de-janeiro","belo-horizonte","salvador","fortaleza","recife","brasilia","curitiba","porto-alegre","manaus"))
    return f'''<footer class="ft"><div class="c">
<div><a class="logo" href="/"><img src="/assets/z.svg" alt="" width="34" height="34"><b>Zunmo</b></a>
<p>Sites e landing pages para pequenos negócios, com botão de WhatsApp e prontos para o Google. Atendimento 100% online para todas as capitais do Brasil.</p></div>
<div><h4>Fale com a gente</h4><ul><li><a href="#" data-wa>WhatsApp {WA_FMT}</a></li><li><a href="/#previa">Pedir prévia grátis</a></li><li><a href="/#planos">Planos e preços</a></li></ul></div>
<div><h4>Cidades</h4><ul>{cid}<li><a href="/#cidades">Ver todas as capitais</a></li></ul></div>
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
<div class="dois"><div class="campo"><label for="f-nome">Seu nome</label><input id="f-nome" name="nome" autocomplete="given-name" required></div>
<div class="campo"><label for="f-neg">Nome do negócio</label><input id="f-neg" name="negocio" autocomplete="organization" required></div></div>
<div class="dois"><div class="campo"><label for="f-whats">WhatsApp com DDD</label><input id="f-whats" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="(00) 00000-0000" required></div>
<div class="campo"><label for="f-cid">Cidade</label><select id="f-cid" name="cidade" required><option value="">Escolha</option>{opts}<option value="Outra cidade">Outra cidade</option></select></div></div>
<div class="campo"><label for="f-site">Já tem site?</label><select id="f-site" name="site"><option>Não tenho</option><option>Tenho, mas quero um novo</option><option>Só tenho Instagram</option></select></div>
<input class="hp" name="empresa_site" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn btn-p" type="submit">Quero minha prévia grátis {ic("arrow")}</button>
<div class="erro" role="alert"></div>
<small>Seus dados são usados só para falar com você sobre o site. Nada de spam.</small>
</div>
<div class="ok" role="status"><div class="ic">{ic("check")}</div><h3>Recebido!</h3><p style="color:var(--tinta-2);margin:6px 0 16px">Abrindo o WhatsApp para você falar com a gente…</p><a class="btn btn-wa" href="#">{ic("wa")} Abrir WhatsApp</a></div>
</form>'''

PLANOS = f'''<div class="planos">
<div class="plano"><h3>Essencial</h3><p class="pd">Para sair do zero e ter seu negócio no Google.</p>
<div class="pr"><small>R$</small>250</div><div class="pg">pagamento único</div>
<ul>
<li>{ic("check")}Site de uma página, feito para o celular</li>
<li>{ic("check")}Botões de WhatsApp e ligação</li>
<li>{ic("check")}Seus serviços, endereço e mapa</li>
<li>{ic("check")}Publicado em até 7 dias após receber suas informações</li>
<li>{ic("check")}1 mês de ajustes grátis</li>
</ul><a class="btn btn-o" href="#previa">Começar pela prévia grátis</a></div>
<div class="plano top"><span class="sel">Mais escolhido</span><h3>Profissional</h3><p class="pd">Para passar confiança e transformar visita em conversa.</p>
<div class="pr"><small>R$</small>300</div><div class="pg">pagamento único</div>
<ul>
<li>{ic("check")}Tudo do Essencial</li>
<li>{ic("check")}Nota e avaliações do Google em destaque</li>
<li>{ic("check")}Seções sobre o negócio e diferenciais</li>
<li>{ic("check")}Até 6 fotos do seu trabalho</li>
<li>{ic("check")}4 meses de ajustes grátis</li>
</ul><a class="btn btn-p" href="#previa">Quero a prévia grátis</a></div>
<div class="plano"><h3>Completo</h3><p class="pd">Para aparecer melhor no Google e mostrar todo o trabalho.</p>
<div class="pr"><small>R$</small>450</div><div class="pg">pagamento único</div>
<ul>
<li>{ic("check")}Tudo do Profissional</li>
<li>{ic("check")}Galeria completa e antes e depois</li>
<li>{ic("check")}Perguntas frequentes no site</li>
<li>{ic("check")}Preparação para o Google: título, descrição e dados estruturados</li>
<li>{ic("check")}Ajuda com domínio próprio e Perfil da Empresa no Google</li>
<li>{ic("check")}Prioridade na entrega e 4 meses de ajustes grátis</li>
</ul><a class="btn btn-o" href="#previa">Começar pela prévia grátis</a></div>
</div>
<p class="obs">Troca de telefone e inclusão de fotos são grátis para sempre, em todos os planos. Domínio próprio (.com.br) é opcional e custa cerca de R$ 40 por ano, pago direto no registro.br.</p>'''

EXEMPLOS = [
 ("lava-jato",1,"Brilho Lava Jato","Fortaleza","Lava jato","Visual premium, com antes e depois"),
 ("chaveiro",3,"Chaveiro Central","Recife","Chaveiro","Botão de ligação sempre à vista"),
 ("vidracaria",2,"Cristal Vidros","Porto Alegre","Vidraçaria","Galeria de projetos e orçamento"),
 ("assistencia-celular",1,"Conecta Cell","Salvador","Assistência técnica","Marcas atendidas e prazos"),
 ("serralheria",2,"Forte Serralheria","Belo Horizonte","Serralheria","Serviços sob medida e contato rápido"),
]
def exemplos():
    out = []
    import urllib.parse as up
    for s, v, n, c, tipo, frase in EXEMPLOS:
        q = up.urlencode({"v": v, "n": n, "w": WA, "c": c, "r": "4.9", "a": "87", "p": "0"}, quote_via=up.quote)
        u = f"{MODELOS}/{s}?{q}"
        out.append(f'<div class="fone"><div class="tela"><iframe src="{e(u)}" title="Exemplo de site para {e(tipo.lower())}" loading="lazy" tabindex="-1"></iframe><a href="{e(u)}" target="_blank" rel="noopener" aria-label="Abrir exemplo de {e(tipo.lower())}"></a></div><h3>{e(tipo)}</h3><p>{e(frase)} · <a href="{e(u)}" target="_blank" rel="noopener">abrir</a></p></div>')
    return '<div class="ex">' + "".join(out) + '</div>'

INCLUI = [
 ("wa","Botão de WhatsApp","Fixo na tela, com mensagem pronta"),
 ("search","Pronto para o Google","Título, descrição e dados certos"),
 ("phone","Feito para celular","Onde está quase todo o seu cliente"),
 ("bolt","Rápido de abrir","Ninguém espera site lento"),
 ("pin","Mapa e endereço","Cliente chega sem se perder"),
 ("star","Suas avaliações","A nota do Google trabalhando por você"),
 ("img","Fotos do seu trabalho","Galeria e antes e depois"),
 ("wrench","Ajustes inclusos","Grátis no início, sem surpresa depois"),
]
def inclui():
    return '<div class="inc">' + "".join(f'<div>{ic(i)}<p><b>{e(t)}</b><span>{e(d)}</span></p></div>' for i,t,d in INCLUI) + '</div>'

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

def hero_mock():
    return f'''<div class="mock" aria-hidden="true">
<div class="badge"><b>+ contatos</b>vindos do Google</div>
<div class="win"><div class="top"><i></i><i></i><i></i></div><div class="body">
<div class="nm">Seu Negócio</div><div class="st"><b>★★★★★</b> 4,9 · 120 avaliações</div>
<div class="ln"></div><div class="ln s"></div>
<svg class="ch" viewBox="0 0 300 110" preserveAspectRatio="none"><defs><linearGradient id="hg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7C3AED" stop-opacity=".35"/><stop offset="1" stop-color="#7C3AED" stop-opacity="0"/></linearGradient></defs><path d="M0 95 L50 82 L100 86 L150 60 L200 52 L250 28 L300 12 L300 110 L0 110Z" fill="url(#hg)"/><path d="M0 95 L50 82 L100 86 L150 60 L200 52 L250 28 L300 12" fill="none" stroke="#7C3AED" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div class="wbtn">{ic("wa")} Pedir orçamento</div></div></div>
<div class="bubble"><span class="av">{ic("wa")}</span><span><small>Nova mensagem · agora</small><b>Oi! Vi seu site no Google, faz orçamento?</b></span></div>
</div>'''

FAIXA = f'''<div class="faixa"><div class="c">
<div>{ic("eye")}<p><b>Prévia grátis</b>você vê antes de pagar</p></div>
<div>{ic("clock")}<p><b>Pronto em até 7 dias</b>depois da aprovação</p></div>
<div>{ic("wa")}<p><b>Direto no WhatsApp</b>sem formulário complicado</p></div>
<div>{ic("search")}<p><b>Pronto para o Google</b>e rápido no celular</p></div>
</div></div>'''

def cidades_links():
    return '<div class="cid">' + "".join(f'<a href="/criacao-de-site/{c[0]}">Criação de site em {e(c[1])}</a>' for c in sorted(CAP, key=lambda x: x[1])) + '</div>'

# ---------- home ----------
def home():
    title = "Zunmo | Criação de sites para pequenos negócios a partir de R$ 250"
    desc = "Site profissional com botão de WhatsApp e pronto para o Google, a partir de R$ 250. Veja uma prévia grátis antes de pagar. Atendemos todas as capitais do Brasil."
    s = head(title, desc, "/", [ORG, faq_ld(FAQ), {"@context":"https://schema.org","@type":"WebSite","name":"Zunmo","url":SITE+"/","inLanguage":"pt-BR"}])
    s += header()
    s += f'''<main>
<section class="hero"><div class="c">
<div>
<span class="tag"><i></i>Prévia grátis em até 24h</span>
<h1>Seu negócio no Google, com clientes chegando <span class="grad">pelo WhatsApp.</span></h1>
<p class="lead">A Zunmo cria sites simples e rápidos para pequenos negócios. Você vê a prévia do seu site de graça e só paga se gostar, a partir de <b style="color:#fff">R$ 250</b>, sem mensalidade.</p>
<div class="ctas"><a class="btn btn-p" href="#previa">Quero minha prévia grátis {ic("arrow")}</a><a class="btn btn-o" href="#" data-wa>{ic("wa")} Falar no WhatsApp</a></div>
<div class="mini"><span>{ic("check")}Sem mensalidade</span><span>{ic("check")}Todas as capitais</span><span>{ic("check")}Prévia grátis</span></div>
</div>
{hero_mock()}
</div></section>
{FAIXA}

<section class="sec alt"><div class="c">
<p class="kick">Por que ter um site</p>
<h2>Quem procura no Google e não acha você, chama o concorrente.</h2>
<p class="sub">Seu cliente pesquisa "perto de mim" no celular, compara duas ou três opções e manda mensagem para quem passa mais confiança. Instagram ajuda, mas não aparece nessa busca do mesmo jeito.</p>
<div class="prob">
<div class="card"><div class="ic">{ic("search")}</div><h3>Aparecer na busca</h3><p>Um site com seus serviços, sua cidade e seu bairro ajuda o Google a mostrar você para quem já está procurando.</p></div>
<div class="card"><div class="ic">{ic("shield")}</div><h3>Passar confiança</h3><p>Fotos do trabalho, avaliações reais e endereço claro fazem o cliente escolher você antes de perguntar preço.</p></div>
<div class="card"><div class="ic">{ic("wa")}</div><h3>Virar conversa</h3><p>Um toque e o cliente cai no seu WhatsApp com a mensagem pronta. Sem formulário perdido, sem e-mail esquecido.</p></div>
</div></div></section>

<section class="sec dark" id="como-funciona"><div class="c">
<p class="kick">Como funciona</p>
<h2>Você vê o site pronto antes de pagar.</h2>
<p class="sub">Sem reunião, sem contrato longo. Tudo pelo WhatsApp.</p>
<div class="passos">
<div class="passo"><h3>Você pede a prévia</h3><p>Manda o nome do negócio, a cidade e o WhatsApp pelo formulário ou direto na conversa.</p><small>30 segundos</small></div>
<div class="passo"><h3>A gente monta e te mostra</h3><p>Criamos a prévia com o nome, a cara e os serviços do seu negócio e mandamos o link para você ver no celular.</p><small>em até 24 horas úteis</small></div>
<div class="passo"><h3>Gostou? Publicamos</h3><p>Você escolhe o plano, manda fotos e ajustes, e o site vai para o ar com seu WhatsApp e seu endereço.</p><small>em até 7 dias</small></div>
</div></div></section>

<section class="sec" id="exemplos"><div class="c">
<p class="kick">Exemplos</p>
<h2>Modelos feitos para quem vende serviço local.</h2>
<p class="sub">Cada negócio ganha cores, textos e fotos próprios. Toque em um modelo para ver funcionando.</p>
{exemplos()}
</div></section>

<section class="sec alt"><div class="c">
<p class="kick">O que vem no site</p>
<h2>Tudo o que um pequeno negócio precisa, sem enrolação.</h2>
<p class="sub">Nada de sistema complicado para você cuidar. A gente entrega pronto e cuida dos ajustes.</p>
{inclui()}
</div></section>

<section class="sec dark" id="planos"><div class="c">
<div class="center"><p class="kick">Planos</p><h2>Preço justo, pago uma vez só.</h2><p class="sub">Escolha depois de ver a prévia. Sem mensalidade e sem fidelidade.</p></div>
{PLANOS}
</div></section>

<section class="sec" id="cidades"><div class="c">
<p class="kick">Onde atendemos</p>
<h2>Atendemos negócios em todas as capitais do Brasil.</h2>
<p class="sub">O atendimento é 100% online. Escolha sua cidade para ver como funciona aí.</p>
{cidades_links()}
</div></section>

<section class="sec alt" id="duvidas"><div class="c">
<div class="center"><p class="kick">Dúvidas</p><h2>Perguntas frequentes</h2></div>
{faq(FAQ)}
</div></section>

<section class="sec dark" id="previa"><div class="c form-w">
<div><p class="kick">Prévia grátis</p><h2>Veja como seu site vai ficar, sem pagar nada.</h2>
<p class="sub" style="margin-bottom:24px">Preencha e a gente te chama no WhatsApp com a prévia pronta.</p>
<ul><li>{ic("check")}Prévia em até 24 horas úteis</li><li>{ic("check")}Sem compromisso: só paga se gostar</li><li>{ic("check")}A partir de R$ 250, sem mensalidade</li><li>{ic("check")}Prefere conversar? <a href="#" data-wa style="color:#fff;font-weight:600">Chame no WhatsApp</a></li></ul></div>
{form()}
</div></section>
</main>'''
    s += footer()
    return s

# ---------- cidade ----------
def cidade(c, i):
    slug, nome, uf, estado, reg, bairros = c
    ns = [NICHOS[(i + k) % len(NICHOS)] for k in (0, 3, 6)]
    title = f"Criação de site em {nome} ({uf}) a partir de R$ 250 | Zunmo"
    desc = f"Site profissional para negócios de {nome}, com botão de WhatsApp, mapa e avaliações do Google. Prévia grátis em até 24h e sem mensalidade. Atendimento online."
    faq_c = [
      (f"Vocês atendem negócios de {nome}?", f"Sim. Atendemos negócios de {nome} e de todo o estado d{'o' if estado in ('Acre','Amapá','Amazonas','Ceará','Distrito Federal','Espírito Santo','Maranhão','Mato Grosso','Mato Grosso do Sul','Pará','Paraná','Piauí','Rio de Janeiro','Rio Grande do Norte','Rio Grande do Sul','Tocantins') else 'e' if estado in ('Alagoas','Rondônia','Roraima','Santa Catarina','São Paulo','Sergipe','Goiás','Minas Gerais','Pernambuco') else 'a'} {estado}. O atendimento é todo online, pelo WhatsApp, então não precisa marcar reunião."),
      (f"Quanto custa um site para empresa em {nome}?", "Os planos custam R$ 250 (Essencial), R$ 300 (Profissional) e R$ 450 (Completo), pagos uma vez só. Não tem mensalidade."),
      ("O site coloca meu endereço e o mapa?", f"Sim. O site mostra o endereço do seu negócio em {nome} com o mapa, para o cliente chegar sem se perder, além do botão de ligação e do WhatsApp."),
      FAQ[0], FAQ[2],
    ]
    svc = {"@context":"https://schema.org","@type":"Service","name":f"Criação de site em {nome}","serviceType":"Criação de sites","provider":{"@id":SITE+"/#empresa"},
           "areaServed":{"@type":"City","name":nome,"containedInPlace":{"@type":"State","name":estado}},
           "offers":[{"@type":"Offer","price":"250","priceCurrency":"BRL","name":"Site Essencial"},{"@type":"Offer","price":"300","priceCurrency":"BRL","name":"Site Profissional"},{"@type":"Offer","price":"450","priceCurrency":"BRL","name":"Site Completo"}]}
    bc = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Zunmo","item":SITE+"/"},{"@type":"ListItem","position":2,"name":f"Criação de site em {nome}","item":f"{SITE}/criacao-de-site/{slug}"}]}
    s = head(title, desc, f"/criacao-de-site/{slug}", [ORG, svc, bc, faq_ld(faq_c)])
    s += header()
    wa_msg = f"Oi! Tenho um negócio em {nome} e quero a prévia grátis do meu site."
    vizinhas = [x for x in CAP if x[4] == reg and x[0] != slug][:4]
    s += f'''<main>
<section class="hero"><div class="c">
<div>
<nav class="bc" aria-label="Você está em"><a href="/">Zunmo</a> › Criação de site em {e(nome)}</nav>
<span class="tag"><i></i>Atendemos {e(nome)} · {uf}</span>
<h1>Criação de site em {e(nome)} para quem quer <span class="grad">mais clientes no WhatsApp.</span></h1>
<p class="lead">Sites simples e rápidos para pequenos negócios de {e(nome)}, com seu endereço no mapa, suas avaliações do Google e o botão do WhatsApp sempre à vista. Prévia grátis e a partir de <b style="color:#fff">R$ 250</b>.</p>
<div class="ctas"><a class="btn btn-p" href="#previa">Quero minha prévia grátis {ic("arrow")}</a><a class="btn btn-o" href="#" data-wa="{e(wa_msg)}">{ic("wa")} Falar no WhatsApp</a></div>
<div class="mini"><span>{ic("check")}Atendimento online</span><span>{ic("check")}Sem mensalidade</span><span>{ic("check")}Pronto em até 7 dias</span></div>
</div>
{hero_mock()}
</div></section>
{FAIXA}

<section class="sec alt"><div class="c dois-col">
<div><p class="kick">{e(nome)} · {e(estado)}</p>
<h2>Quem busca "perto de mim" em {e(nome)} precisa achar você.</h2>
<div class="bairros">{"".join(f"<span>{e(b)}</span>" for b in bairros)}<span>e toda a cidade</span></div></div>
<div><p>{e(REG[reg])}</p>
<p>Não importa o bairro ({e(bairros[0])}, {e(bairros[1])}, {e(bairros[2])} ou qualquer outro de {e(nome)}): o site deixa claro onde você está, o que você faz e como falar com você. O cliente vê a nota do Google, confere o mapa e chama no WhatsApp em um toque.</p>
<p>Você não precisa ir a lugar nenhum: a gente monta a prévia, manda pelo WhatsApp e só publica depois que você aprovar.</p></div>
</div></section>

<section class="sec"><div class="c">
<p class="kick">Para quem é</p>
<h2>Negócios de {e(nome)} que mais ganham com um site</h2>
<p class="sub">Qualquer negócio local pode ter o seu. Estes são alguns que mais sentem a diferença:</p>
<div class="prob">{"".join(f'<div class="card"><div class="ic">{ic(["users","star","pin"][k])}</div><h3>{e(n[0])}</h3><p>{e(n[1])}</p></div>' for k,n in enumerate(ns))}</div>
</div></section>

<section class="sec dark" id="como-funciona"><div class="c">
<p class="kick">Como funciona</p>
<h2>Do pedido ao site no ar, sem sair do WhatsApp.</h2>
<div class="passos" style="margin-top:40px">
<div class="passo"><h3>Você pede a prévia</h3><p>Manda o nome do negócio e o bairro em {e(nome)}.</p><small>30 segundos</small></div>
<div class="passo"><h3>A gente monta e te mostra</h3><p>Você recebe o link da prévia e vê no celular como vai ficar.</p><small>em até 24 horas úteis</small></div>
<div class="passo"><h3>Gostou? Publicamos</h3><p>Com suas fotos, seus serviços e seu endereço em {e(nome)}.</p><small>em até 7 dias</small></div>
</div></div></section>

<section class="sec" id="exemplos"><div class="c">
<p class="kick">Exemplos</p>
<h2>Veja alguns modelos funcionando.</h2>
<p class="sub">O seu ganha o nome, as cores e os serviços do seu negócio.</p>
{exemplos()}
</div></section>

<section class="sec dark" id="planos"><div class="c">
<div class="center"><p class="kick">Planos</p><h2>Quanto custa um site em {e(nome)}</h2><p class="sub">O mesmo preço para todo o Brasil, pago uma vez só.</p></div>
{PLANOS}
</div></section>

<section class="sec alt" id="duvidas"><div class="c">
<div class="center"><p class="kick">Dúvidas</p><h2>Perguntas de quem é de {e(nome)}</h2></div>
{faq(faq_c)}
</div></section>

<section class="sec dark" id="previa"><div class="c form-w">
<div><p class="kick">Prévia grátis</p><h2>Peça a prévia do site do seu negócio em {e(nome)}.</h2>
<p class="sub" style="margin-bottom:24px">A gente te chama no WhatsApp com o link pronto.</p>
<ul><li>{ic("check")}Prévia em até 24 horas úteis</li><li>{ic("check")}Só paga se gostar</li><li>{ic("check")}A partir de R$ 250, sem mensalidade</li></ul></div>
{form(nome)}
</div></section>

<section class="sec"><div class="c">
<p class="kick">Também atendemos</p>
<h2 style="font-size:26px">Outras capitais da região {e(reg)}</h2>
<div class="cid" style="margin-top:20px">{"".join(f'<a href="/criacao-de-site/{v[0]}">Criação de site em {e(v[1])}</a>' for v in vizinhas)}<a href="/#cidades">Todas as capitais</a></div>
</div></section>
</main>'''
    s += footer()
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
