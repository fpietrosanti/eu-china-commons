#!/usr/bin/env node
// Inspect (no submit) or fill+submit a public contact form in the shared Chrome (CDP 9223).
// node cdp_forms.js inspect URL...   |   node cdp_forms.js send URL MESSAGEFILE  (name/e-mail/subject fixed below)
// Never solves CAPTCHAs: pages with a CAPTCHA/reCAPTCHA/hCaptcha/Turnstile widget are reported and skipped.
const WebSocket = require('/home/euchina/eu-china-commons/tools/llm_panel/node_modules/ws');
const fs = require('fs'); const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const ME = { name: 'Fabio Pietrosanti', email: 'contact@eu-china-commons.eu', org: 'Associazione Hermes', subject: 'Invitation: open EU–China digital commons research' };
async function open(url) {
  const t = await (await fetch('http://127.0.0.1:9223/json/new?about:blank', { method: 'PUT' })).json();
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => ws.on('open', r));
  let id = 0; const pend = {}; ws.on('message', (m) => { const d = JSON.parse(m); if (d.id && pend[d.id]) pend[d.id](d); });
  const send = (method, params = {}) => new Promise((r) => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Page.enable'); await send('Page.navigate', { url }); await sleep(9000);
  const ev = async (expr) => (await send('Runtime.evaluate', { returnByValue: true, expression: expr })).result.result.value;
  return { ev, close: async () => { ws.close(); await fetch('http://127.0.0.1:9223/json/close/' + t.id).catch(() => {}); } };
}
const INSPECT = `JSON.stringify({title:document.title, captcha:!!document.querySelector('iframe[src*=recaptcha],iframe[src*=hcaptcha],.g-recaptcha,.h-captcha,.cf-turnstile,[class*=captcha i],[id*=captcha i],input[name*=captcha i]'),
 forms:[...document.forms].map(f=>({action:f.action,fields:[...f.elements].filter(e=>e.name||e.id).map(e=>e.tagName+':'+(e.type||'')+':'+(e.name||e.id)).slice(0,20)}))})`;
(async () => {
  const [mode, url, mf] = process.argv.slice(2);
  if (mode === 'inspect') for (const u of process.argv.slice(3)) { const p = await open(u); try { console.log(u, await p.ev(INSPECT)); } finally { await p.close(); } await sleep(4000); }
  if (mode === 'send') {
    const msg = fs.readFileSync(mf, 'utf8'); const p = await open(url);
    try {
      const info = JSON.parse(await p.ev(INSPECT));
      if (info.captcha) { console.log('SKIP captcha', url); return; }
      const fill = `(()=>{const M=${JSON.stringify(msg)},ME=${JSON.stringify(ME)};
        const forms=[...document.forms].filter(f=>f.querySelector('textarea')&&!/search|login|newsletter/i.test(f.action+f.className));
        if(!forms.length) return 'noform'; const f=forms[0];
        const set=(e,v)=>{const s=Object.getOwnPropertyDescriptor(e.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype,'value').set;s.call(e,v);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));};
        let n=0; for(const e of f.elements){const k=(e.name+' '+e.id+' '+(e.placeholder||'')).toLowerCase(); if(e.tagName==='TEXTAREA'){set(e,M);n++;}
          else if(e.tagName==='INPUT'&&/^(text|email|tel|)$/.test(e.type)){ if(/mail/.test(k)||e.type==='email'){set(e,ME.email);n++} else if(/subj|ogget|asunto|betreff|titolo|title/.test(k)){set(e,ME.subject);n++} else if(/org|company|azienda|empresa|ente/.test(k)){set(e,ME.org);n++} else if(/phone|tel|cell/.test(k)){} else if(/name|nome|nombre|nom/.test(k)){set(e,ME.name);n++} }
          else if(e.type==='checkbox'&&/privacy|consent|accett|acept|gdpr|agree/.test(k)){e.checked=true;e.dispatchEvent(new Event('change',{bubbles:true}));n++} }
        window.__f=f; return 'filled '+n;})()`;
      console.log(url, await p.ev(fill));
      console.log('submit', await p.ev(`(()=>{const f=window.__f; if(!f) return 'no'; const b=f.querySelector('[type=submit],button:not([type=button])'); if(b){b.click();return 'clicked'} f.submit(); return 'submitted'})()`));
      await sleep(6000); console.log('after:', (await p.ev('document.body.innerText.slice(0,300).replace(/\\s+/g," ")')));
    } finally { await p.close(); }
  }
})();
