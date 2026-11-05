// Muda o status dos cards de prospecção no ClickUp a partir da fila de envio (/fila).
// Variáveis de ambiente na Vercel: CLICKUP_TOKEN (pk_...) e FILA_KEY (chave que você cola na fila).
const LIST_ID = process.env.CLICKUP_LIST_ID || "901329249876";
const MAPA = {
  enviada:       ["1ª enviada", 3],
  followup:      ["follow-up enviado", 4],
  respondeu:     ["respondeu", null],
  sem_whatsapp:  ["sem whatsapp", null],
  sem_interesse: ["sem interesse", null],
  a_contatar:    ["a contatar", null],
};

module.exports = async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method !== "POST") { res.setHeader("Allow", "POST"); return res.status(405).json({ ok: false, erro: "método" }); }
  let b = req.body;
  if (typeof b === "string") { try { b = JSON.parse(b); } catch (e) { b = {}; } }
  b = b || {};

  if (!process.env.FILA_KEY || !process.env.CLICKUP_TOKEN) return res.status(200).json({ ok: false, erro: "servidor sem FILA_KEY ou CLICKUP_TOKEN" });
  if (String(b.chave || "") !== process.env.FILA_KEY) return res.status(401).json({ ok: false, erro: "chave errada" });

  const auth = { "Authorization": process.env.CLICKUP_TOKEN, "Content-Type": "application/json" };

  if (b.acao === "estado") {
    // devolve os cards que já saíram de "a contatar", para a fila não repetir abordagem
    const out = [];
    for (let page = 0; page < 10; page++) {
      const r = await fetch("https://api.clickup.com/api/v2/list/" + LIST_ID + "/task?include_closed=true&subtasks=false&page=" + page, { headers: auth }).catch(() => null);
      if (!r || !r.ok) return res.status(200).json({ ok: false, erro: "ClickUp " + (r ? r.status : "rede") });
      const j = await r.json();
      for (const tk of j.tasks || []) {
        const s = ((tk.status && tk.status.status) || "").toLowerCase();
        if (s && s !== "a contatar") out.push([tk.id, s, tk.due_date ? Number(tk.due_date) : null, Number(tk.date_updated) || null]);
      }
      if (j.last_page || !(j.tasks || []).length) break;
    }
    return res.status(200).json({ ok: true, cards: out });
  }

  if (b.acao === "teste") {
    const r = await fetch("https://api.clickup.com/api/v2/list/" + LIST_ID, { headers: auth }).catch(() => null);
    return res.status(200).json(r && r.ok ? { ok: true } : { ok: false, erro: "token do ClickUp recusado" });
  }

  const id = String(b.id || "");
  if (!/^[a-z0-9]{5,12}$/.test(id) || !MAPA[b.acao]) return res.status(400).json({ ok: false, erro: "dados inválidos" });
  const [status, dias] = MAPA[b.acao];
  const body = { status };
  if (dias) { body.due_date = Date.now() + dias * 86400000; body.due_date_time = false; }

  try {
    const r = await fetch("https://api.clickup.com/api/v2/task/" + id, { method: "PUT", headers: auth, body: JSON.stringify(body) });
    if (!r.ok) { console.error("ClickUp", r.status, await r.text()); return res.status(200).json({ ok: false, erro: "ClickUp " + r.status }); }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e);
    return res.status(200).json({ ok: false, erro: "falha de rede" });
  }
};
