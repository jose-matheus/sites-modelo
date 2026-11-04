// Recebe o formulário do site e cria um card no ClickUp (lista Prospecção).
// Variável de ambiente necessária na Vercel: CLICKUP_TOKEN (token pessoal pk_...)
const LIST_ID = process.env.CLICKUP_LIST_ID || "901329249876";

function limpa(v, max) {
  return String(v == null ? "" : v).replace(/[\u0000-\u001f]/g, " ").trim().slice(0, max);
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ ok: false });
  }
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};

  // honeypot: robôs preenchem o campo escondido
  if (b.empresa_site) return res.status(200).json({ ok: true });

  const nome = limpa(b.nome, 80);
  const negocio = limpa(b.negocio, 100);
  const whatsapp = limpa(b.whatsapp, 20).replace(/\D/g, "");
  const cidade = limpa(b.cidade, 60);
  const site = limpa(b.site, 40);
  const origem = limpa(b.origem, 120);

  if (!nome || !negocio || whatsapp.length < 10 || !cidade) {
    return res.status(400).json({ ok: false, erro: "dados incompletos" });
  }
  if (!process.env.CLICKUP_TOKEN) {
    console.error("CLICKUP_TOKEN não configurado");
    return res.status(200).json({ ok: false, erro: "sem token" });
  }

  const wa = "55" + whatsapp.replace(/^55/, "");
  const descricao = [
    "**Lead do site Zunmo**",
    "",
    "- **Nome:** " + nome,
    "- **Negócio:** " + negocio,
    "- **WhatsApp:** " + whatsapp + " (https://wa.me/" + wa + ")",
    "- **Cidade:** " + cidade,
    "- **Já tem site:** " + (site || "não informado"),
    "- **Página de origem:** " + (origem || "/"),
    "- **Recebido em:** " + new Date().toLocaleString("pt-BR", { timeZone: "America/Sao_Paulo" })
  ].join("\n");

  try {
    const r = await fetch("https://api.clickup.com/api/v2/list/" + LIST_ID + "/task", {
      method: "POST",
      headers: { "Authorization": process.env.CLICKUP_TOKEN, "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "🌐 " + negocio + " (" + cidade + ") — veio pelo site",
        markdown_description: descricao,
        status: "respondeu",
        priority: 1,
        tags: ["site zunmo"]
      })
    });
    if (!r.ok) {
      console.error("ClickUp respondeu", r.status, await r.text());
      return res.status(200).json({ ok: false });
    }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error("Falha ao criar card", e);
    return res.status(200).json({ ok: false });
  }
};
