#!/usr/bin/env node
// Reads public contact pages in the shared Chrome (real browser, CDP 9223) and prints the e-mail addresses published there.
// Usage: node cdp_contacts.js URL [URL...]. One page at a time, 4 s apart, no login, no forms, no CAPTCHA solving (challenge pages are reported as such).
const WebSocket = require('/home/euchina/eu-china-commons/tools/llm_panel/node_modules/ws');
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function page(url) {
  const t = await (await fetch('http://127.0.0.1:9223/json/new?about:blank', { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => ws.on('open', r));
  let id = 0; const pend = {};
  ws.on('message', (m) => { const d = JSON.parse(m); if (d.id && pend[d.id]) pend[d.id](d); });
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  try {
    await send('Page.enable'); await send('Page.navigate', { url }); await sleep(9000);
    const r = await send('Runtime.evaluate', { returnByValue: true, expression: "JSON.stringify({title:document.title,text:document.body?document.body.innerText.slice(0,200000):'',links:[...document.querySelectorAll('a[href^=mailto]')].map(a=>a.href)})" });
    return JSON.parse(r.result.result.value);
  } finally { ws.close(); await fetch('http://127.0.0.1:9223/json/close/' + t.id).catch(() => {}); }
}
(async () => {
  for (const u of process.argv.slice(2)) {
    try {
      const p = await page(u); const txt = (p.text + ' ' + p.links.join(' ')).replace(/\s*[\[\(]\s*(at|chiocciola)\s*[\]\)]\s*/gi, '@');
      const em = [...new Set((txt.match(/[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g) || []).map((x) => x.toLowerCase()))];
      const ch = /just a moment|captcha|attention required|access denied|安全验证/i.test(p.title + p.text.slice(0, 500));
      console.log(JSON.stringify({ url: u, title: p.title.slice(0, 80), challenge: ch, emails: em.slice(0, 15) }));
    } catch (e) { console.log(JSON.stringify({ url: u, error: String(e).slice(0, 100) })); }
    await sleep(4000);
  }
})();
