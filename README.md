# Sites modelo e site Zunmo

Conjunto de sites estáticos publicados na **Vercel** para vender criação de sites a pequenos
negócios locais. Tem duas partes:

1. **Modelos de prévia** (raiz do repositório): sites de demonstração para 5 nichos, cada um com
   3 variações visuais, personalizados pela URL com o nome do cliente.
2. **Site Zunmo** (`zunmo/`): site institucional com páginas por cidade geradas por script,
   formulário de contato que vira card no ClickUp e uma fila de prospecção protegida por login.

## 1. Modelos de prévia

| Nicho | Arquivo | Variações |
|---|---|---|
| Lava-jato e estética automotiva | `lava-jato.html` | Premium, Moderno, Esportivo |
| Serralheria e metalúrgica | `serralheria.html` | Industrial, Corporativo, Sob medida |
| Vidraçaria | `vidracaria.html` | Minimalista, Premium, Comercial |
| Chaveiro | `chaveiro.html` | Emergência 24h, Atendimento rápido, Profissional |
| Assistência técnica de celulares | `assistencia-celular.html` | Tecnológico, Clean, Premium tech |

Cada página só define os textos e cores do nicho (`window.NICHO`). Quem monta a página é um
motor único em `assets/engine.js` + `assets/engine.css`, que lê os parâmetros da URL:

| Parâmetro | Uso |
|---|---|
| `v` | variação visual (1, 2 ou 3) |
| `n` | nome do negócio |
| `w` | WhatsApp (botões de contato) |
| `e`, `c` | endereço e cidade |
| `r`, `a` | nota e número de avaliações |

Exemplo: `/lava-jato?v=2&n=Brilho%20Car&c=Fortaleza`. Assim, um único arquivo gera uma prévia
personalizada para cada cliente em potencial, sem precisar de backend.

`lead.html` é um painel de apoio à abordagem: monta a mensagem e os links de WhatsApp de cada contato.

## 2. Site Zunmo (`zunmo/`)

- **Gerador estático (`_gen/gen.py`):** um script Python gera a página inicial, as 27 páginas
  "criação de site em <capital>" (com bairros e região de cada cidade para SEO local), o
  `sitemap.xml` e o `robots.txt`, a partir de modelos em `_gen/tpl.py`.
- **Formulário de contato (`api/lead.js`):** função serverless da Vercel que valida e limpa os
  dados, descarta robôs com um campo *honeypot* e cria um card na lista de prospecção do
  **ClickUp** pela API, com link direto para o WhatsApp do contato.
- **Fila de prospecção (`fila.html` + `api/fila.js`):** página interna para acompanhar a
  abordagem. Ao abrir, busca no ClickUp os cards que já foram contatados (para não repetir
  abordagem); cada clique muda o status do card e agenda o próximo follow-up.
- **Login (`middleware.js`):** *Edge Middleware* da Vercel com autenticação Basic na fila,
  comparação de senha em tempo constante e suporte a acentos. Sem as variáveis configuradas,
  a página fica bloqueada para todos.

```
Visitante ─► página da cidade ─► formulário ─► /api/lead ─► ClickUp (card "respondeu")
Eu ─► /fila (login) ─► /api/fila ─► ClickUp (status + data do follow-up)
```

## Configuração (variáveis na Vercel)

| Variável | Uso |
|---|---|
| `CLICKUP_TOKEN` | token da API do ClickUp |
| `CLICKUP_LIST_ID` | lista de prospecção (opcional) |
| `FILA_KEY` | chave que a fila envia para a API |
| `FILA_USER`, `FILA_PASS` | login da fila |

## Como rodar

```bash
python3 zunmo/_gen/gen.py     # gera as páginas do Zunmo
npx vercel dev                # serve localmente com as funções e o middleware
```

## Tecnologias

HTML, CSS e JavaScript sem framework, Python (geração estática), Vercel (hospedagem, funções
serverless e Edge Middleware), API do ClickUp, SEO local (sitemap, páginas por cidade).
