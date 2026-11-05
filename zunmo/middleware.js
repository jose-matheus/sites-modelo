// Login (Basic Auth) para a fila de envio. Variáveis na Vercel: FILA_USER e FILA_PASS.
// Sem as variáveis configuradas, a fila fica bloqueada para todo mundo.
export const config = { matcher: ["/fila", "/fila.html", "/fila/:path*"] };

function negar() {
  return new Response("Acesso restrito.", {
    status: 401,
    headers: { "WWW-Authenticate": 'Basic realm="Fila Zunmo", charset="UTF-8"', "Cache-Control": "no-store" },
  });
}

function iguais(a, b) {
  if (typeof a !== "string" || typeof b !== "string" || a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}

export default function middleware(request) {
  const user = (process.env.FILA_USER || "").trim(), pass = (process.env.FILA_PASS || "").trim();
  if (!user || !pass) return negar();
  const h = request.headers.get("authorization") || "";
  if (!h.startsWith("Basic ")) return negar();
  let dec = "";
  try {
    const bin = atob(h.slice(6).trim());
    dec = new TextDecoder().decode(Uint8Array.from(bin, (c) => c.charCodeAt(0))); // aceita acentos na senha
  } catch (e) { return negar(); }
  const i = dec.indexOf(":");
  if (i < 0) return negar();
  if (iguais(dec.slice(0, i), user) && iguais(dec.slice(i + 1), pass)) return; // segue para a página
  return negar();
}
