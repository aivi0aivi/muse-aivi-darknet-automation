#!/usr/bin/env node
// AIVI DARKNET — render se pehle automatic QA gate (hamara apna code, koi third-party/repo code nahi).
// Boss order: text ke upar text sabse badi galti hai. QA FAIL = render NAHI hoga.
// ALL UPDATE 22 Dec 2026 (Final Check se): static icon / ruki hui / sirf fade-in scene FAIL,
// khaali visual har sample par pakdo (shuru+0.2s, beech, aakhir), 3-style declaration lazmi.
// Usage: node aivi-qa.mjs <scene-dir> [--width 1080 --height 1920] [--first3] [--scene 12 | --scene 12,13] [--time 300]
// Scene-level fix (Boss, 22 Dec 2026): Final Check jis timestamp/scene par reject kare,
// sirf wahi scene --scene/--time se check karo; poori video dobara render nahi.
// Exit: 0 = sab PASS, 1 = QA FAIL, 2 = setup error (dono non-zero par render band).
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';

const args = process.argv.slice(2);
const flag = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const dirArg = args.find(a => !a.startsWith('--') && a !== flag('--width') && a !== flag('--height') && a !== flag('--scene') && a !== flag('--time'));
const W = parseInt(flag('--width', '1080'), 10), H = parseInt(flag('--height', '1920'), 10);
const FIRST3 = args.includes('--first3');
if (!dirArg) { console.error('Usage: node aivi-qa.mjs <scene-dir> [--width 1080 --height 1920] [--first3] [--scene 12,13] [--time 300]'); process.exit(2); }
const DIR = path.resolve(dirArg);
if (!fs.existsSync(path.join(DIR, 'index.html'))) { console.error('QA ERROR: index.html nahi mila:', DIR); process.exit(2); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
const readJson = n => { try { return JSON.parse(fs.readFileSync(path.join(DIR, n), 'utf8')); } catch { return null; } };

// ---- Scene timings: timings.json > scenes.json > DOM data-start (page se) > kinds barabar baant ----
let starts = null, durs = null, timingSource = '';
const timings = readJson('timings.json');
if (timings?.starts?.length) {
  starts = timings.starts;
  durs = timings.durs?.length === starts.length ? timings.durs
    : timings.ends?.length === starts.length ? starts.map((s, i) => timings.ends[i] - s)
    : starts.map((s, i) => (starts[i + 1] ?? timings.total ?? s + 3) - s);
  timingSource = 'timings.json';
}
const scenesJson = readJson('scenes.json');
const kindsJson = readJson('kinds.json');

// ---- Template/kind repeat check (data ho toh; na ho toh SKIP, PASS nahi) ----
function templateCheck() {
  let kinds = null, src = '';
  if (Array.isArray(kindsJson) && kindsJson.length) { kinds = kindsJson.map(k => typeof k === 'string' ? k : (k.kind || k.template || k.type)); src = 'kinds.json'; }
  else if (Array.isArray(scenesJson) && scenesJson.some(s => s && (s.kind || s.template))) { kinds = scenesJson.map(s => s.kind || s.template); src = 'scenes.json kind/template'; }
  else if (Array.isArray(timings?.kinds)) { kinds = timings.kinds; src = 'timings.json kinds'; }
  if (!kinds || kinds.some(k => !k)) return { status: 'FAIL', msg: 'template check FAIL — data nahi (kinds.json / scenes.json kind field mila nahi); template max 2 verify hue bina render band' };
  const count = {}; kinds.forEach(k => count[k] = (count[k] || 0) + 1);
  const over = Object.entries(count).filter(([, c]) => c > 2);
  return over.length
    ? { status: 'FAIL', msg: `template repeat FAIL (${src}): ek kind max 2 baar, zyada wale — ` + over.map(([k, c]) => `${k} x${c}`).join(', ') }
    : { status: 'PASS', msg: `template repeat PASS (${src}): ` + Object.entries(count).map(([k, c]) => `${k} x${c}`).join(', ') };
}

// ---- 3-style declaration check (Boss lock 22 Dec 2026) ----
// Script Writer style choice scene mein likhega: root/body par data-style="cream|dark-neon|diagram"
// ya scene dir mein style.json {"style":"..."} / style.txt. Declaration na ho toh QA FAIL.
// Content se match Final Check dekhega; QA declaration + background palette match pakadta hai.
function declaredStyle() {
  const norm = v => {
    v = String(v || '').toLowerCase().replace(/[ _]+/g, '-');
    if (v.includes('cream')) return 'cream';
    if (v.includes('dark') || v.includes('neon') || v.includes('terminal')) return 'dark-neon';
    if (v.includes('diagram')) return 'diagram';
    return null;
  };
  try {
    const sj = readJson('style.json');
    const fromJson = norm(sj?.style || sj?.declaredStyle || sj?.choice);
    if (fromJson) return { style: fromJson, src: 'style.json' };
  } catch {}
  try {
    const txt = fs.readFileSync(path.join(DIR, 'style.txt'), 'utf8');
    const fromTxt = norm(txt);
    if (fromTxt) return { style: fromTxt, src: 'style.txt' };
  } catch {}
  try {
    const html = fs.readFileSync(path.join(DIR, 'index.html'), 'utf8');
    const m = html.match(/data-style\s*=\s*["']([^"']+)["']/i)
      || html.match(/<meta[^>]+name=["']aivi-style["'][^>]+content=["']([^"']+)["']/i);
    const fromHtml = norm(m?.[1]);
    if (fromHtml) return { style: fromHtml, src: 'index.html data-style' };
  } catch {}
  return { style: null, src: null };
}
const styleDecl = declaredStyle();

// ---- Chrome headless + CDP ----
// Fix 22 Dec 2026: pehle `find /hf-cache-aivi/chrome ...` shell command par nirbhar tha,
// jo queue run mein fail hua (sab qa-*.log mein 'Chrome headless nahi mila') jabki Chrome
// asal mein maujood tha. Ab seedha path/glob check (fs.readdirSync) — find bilkul nahi.
function isExecFile(p) {
  try { fs.accessSync(p, fs.constants.X_OK); return fs.statSync(p).isFile(); } catch { return false; }
}
function globChrome(root) {
  // root/chrome-headless-shell/<version>/chrome-headless-shell-linux64/chrome-headless-shell
  // aur root/chrome/<version>/chrome-linux64/chrome jaise layout, version koi bhi ho.
  const hits = [];
  const walk = (dir, depth) => {
    if (depth < 0) return;
    let ents; try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { return; }
    for (const e of ents) {
      const p = path.join(dir, e.name);
      if (e.isFile() && (e.name === 'chrome-headless-shell' || e.name === 'chrome') && isExecFile(p)) hits.push(p);
      else if (e.isDirectory()) walk(p, depth - 1);
    }
  };
  walk(root, 4);
  // chrome-headless-shell ko pehle, phir sabse naya version (path sort ulta)
  hits.sort((a, b) =>
    (path.basename(b) === 'chrome-headless-shell') - (path.basename(a) === 'chrome-headless-shell')
    || b.localeCompare(a));
  return hits[0] || null;
}
function findChrome() {
  if (process.env.CHROME_BIN && isExecFile(process.env.CHROME_BIN)) return process.env.CHROME_BIN;
  // Pakka known path (22 Dec 2026 verified) — sabse pehle, koi khoj nahi
  const known = '/hf-cache-aivi/chrome/chrome-headless-shell/linux-158.0.8127.107/chrome-headless-shell-linux64/chrome-headless-shell';
  if (isExecFile(known)) return known;
  // Known cache roots mein glob (version badle toh bhi mile)
  const home = process.env.HOME || '';
  const roots = [
    process.env.HYPERFRAMES_CACHE_DIR,
    '/hf-cache-aivi',
    home && path.join(home, 'workspace/faceless-reel-studio/.hf-cache-aivi'),
    home && path.join(home, 'workspace/faceless-reel-studio/.hf-cache'),
    home && path.join(home, '.cache/puppeteer'),
    home && path.join(home, '.cache/ms-playwright'),
  ].filter(Boolean);
  for (const r of roots) { const p = globChrome(r); if (p) return p; }
  for (const c of ['/usr/bin/chromium', '/usr/bin/chromium-browser', '/usr/bin/google-chrome', '/usr/bin/google-chrome-stable']) {
    if (isExecFile(c)) return c;
  }
  for (const c of ['chromium', 'chromium-browser', 'google-chrome', 'google-chrome-stable']) {
    try { const p = execSync(`command -v ${c}`).toString().trim(); if (p && isExecFile(p)) return p; } catch {}
  }
  return null;
}
const chromeBin = findChrome();
if (!chromeBin) { console.error('QA ERROR: Chrome headless nahi mila (CHROME_BIN set karo)'); process.exit(2); }

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.ttf': 'font/ttf', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.mp3': 'audio/mpeg', '.m4a': 'audio/mp4' };
const server = http.createServer((req, res) => {
  const p = path.join(DIR, decodeURIComponent(new URL(req.url, 'http://x').pathname));
  if (!p.startsWith(DIR)) { res.writeHead(403); res.end(); return; }
  fs.readFile(p, (e, d) => { if (e) { res.writeHead(404); res.end(); return; }
    res.writeHead(200, { 'Content-Type': MIME[path.extname(p)] || 'application/octet-stream' }); res.end(d); });
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const httpPort = server.address().port;

const tmp = fs.mkdtempSync(path.join(process.env.TMPDIR || '/tmp', 'aivi-qa-'));
const chrome = spawn(chromeBin, ['--headless', '--disable-gpu-sandbox', '--no-sandbox', '--use-angle=swiftshader',
  '--remote-debugging-port=0', `--window-size=${W},${H}`, '--hide-scrollbars', `--user-data-dir=${tmp}`, 'about:blank'],
  { stdio: ['ignore', 'pipe', 'pipe'], env: { ...process.env, TMPDIR: tmp } });
let wsUrl = null;
await new Promise((resolve, reject) => {
  let buf = ''; const to = setTimeout(() => reject(new Error('Chrome start timeout')), 20000);
  chrome.stderr.on('data', d => { buf += d; const m = buf.match(/DevTools listening on (ws:\/\/\S+)/); if (m) { wsUrl = m[1]; clearTimeout(to); resolve(); } });
  chrome.on('exit', () => { clearTimeout(to); reject(new Error('Chrome band ho gaya: ' + buf.slice(-300))); });
}).catch(e => { console.error('QA ERROR:', e.message); server.close(); process.exit(2); });

// Browser-level WS se page target banao
const bws = new WebSocket(wsUrl); await new Promise(r => bws.onopen = r);
let bid = 0; const bpend = new Map();
bws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && bpend.has(m.id)) { bpend.get(m.id)(m); bpend.delete(m.id); } };
const bsend = (method, params = {}) => new Promise(res => { const i = ++bid; bpend.set(i, res); bws.send(JSON.stringify({ id: i, method, params })); });
const { result: { targetId } } = await bsend('Target.createTarget', { url: 'about:blank' });
const { result: { sessionId } } = await bsend('Target.attachToTarget', { targetId, flatten: true });
let id = 0; const pending = new Map(); const pageErrors = [];
const gsapLocal = (() => { try { return fs.readFileSync(new URL('./vendor/gsap.min.js', import.meta.url)).toString('base64'); } catch { return null; } })();
bws.onmessage = e => { const m = JSON.parse(e.data);
  if (m.method === 'Runtime.exceptionThrown') pageErrors.push(m.params?.exceptionDetails?.exception?.description || m.params?.exceptionDetails?.text || 'page error');
  if (m.method === 'Fetch.requestPaused') { // scene ka GSAP CDN request -> local copy (QA offline, scene file nahi badalti)
    const rid = m.params.requestId;
    if (gsapLocal && /gsap/i.test(m.params.request.url))
      send('Fetch.fulfillRequest', { requestId: rid, responseCode: 200, responseHeaders: [{ name: 'Content-Type', value: 'text/javascript' }], body: gsapLocal });
    else send('Fetch.continueRequest', { requestId: rid });
  }
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else if (m.id && bpend.has(m.id)) { bpend.get(m.id)(m); bpend.delete(m.id); } };
const send = (method, params = {}) => new Promise(res => { const i = ++id; pending.set(i, res);
  bws.send(JSON.stringify({ id: i, sessionId, method, params })); });
const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
  if (r.result?.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || 'page JS error');
  return r.result?.result?.value; };

await send('Page.enable'); await send('Runtime.enable');
if (gsapLocal) await send('Fetch.enable', { patterns: [{ urlPattern: '*gsap*' }] });
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: `http://127.0.0.1:${httpPort}/index.html` });

// Time API ka intezaar: renderAt / __renderAt / seek / GSAP __timelines
let api = null;
for (let i = 0; i < 40 && !api; i++) {
  api = await ev(`(()=>{ if(typeof window.renderAt==='function')return 'renderAt';
    if(typeof window.__renderAt==='function')return '__renderAt';
    if(typeof window.seek==='function')return 'seek';
    const tl=window.__timelines&&(window.__timelines.main||Object.values(window.__timelines)[0]);
    if(tl&&typeof tl.seek==='function')return '__timelines.seek';
    return null; })()`).catch(() => null);
  if (!api) await sleep(500);
}
if (!api) {
  const dbg = await ev(`JSON.stringify({readyState:document.readyState,gsap:typeof window.gsap,timelines:typeof window.__timelines,scripts:[...document.scripts].map(s=>s.src)})`).catch(() => '?');
  console.log(`QA FAIL: ${DIR}`);
  console.log('  time API mila hi nahi (renderAt/__renderAt/seek/__timelines kuch nahi) — frame check ho hi nahi sakta, jhootha PASS nahi. Render band.');
  console.log('  page state:', dbg);
  if (pageErrors.length) console.log('  page JS errors:', [...new Set(pageErrors)].slice(0, 3).join(' | ').slice(0, 500));
  bws.close(); chrome.kill(); server.close(); process.exit(1);
}

// Timings fallback: DOM clips data-start/data-duration, warna kinds/scenes count se barabar baant
if (!starts) {
  const clips = await ev(`(()=>{const seen=new Map();
    document.querySelectorAll('[data-start][data-duration]').forEach(el=>{
      const s=parseFloat(el.dataset.start), d=parseFloat(el.dataset.duration);
      if(isFinite(s)&&isFinite(d)&&d>0) seen.set(s.toFixed(2),{s,d});});
    return [...seen.values()].sort((a,b)=>a.s-b.s);})()`);
  if (clips?.length > 1) { starts = clips.map(c => c.s); durs = clips.map(c => c.d); timingSource = 'DOM data-start/data-duration'; }
}
if (!starts) {
  const n = (Array.isArray(kindsJson) && kindsJson.length) || (Array.isArray(scenesJson) && scenesJson.length) || 0;
  const total = await ev(`(()=>{const tl=window.__timelines&&(window.__timelines.main||Object.values(window.__timelines)[0]);
    return tl&&tl.totalDuration?tl.totalDuration():(tl&&tl.duration?tl.duration():0);})()`).catch(() => 0);
  if (n > 0 && total > 0) { const step = total / n; starts = Array.from({ length: n }, (_, i) => i * step); durs = Array(n).fill(step); timingSource = `kinds/scenes count (${n}) x timeline total ${total.toFixed(1)}s barabar baant (approx)`; }
}
if (!starts) {
  console.log(`QA FAIL: ${DIR}`);
  console.log('  scene timings mile hi nahi (timings.json/scenes.json/DOM data-start/kinds kuch nahi) — jhootha PASS nahi. Render band.');
  bws.close(); chrome.kill(); server.close(); process.exit(1);
}

const SEEK = t => `(()=>{ const t=${t}; let used=null;
  if(typeof window.renderAt==='function'){window.renderAt(t);used='renderAt';}
  else if(typeof window.__renderAt==='function'){window.__renderAt(t);used='__renderAt';}
  else if(typeof window.seek==='function'){window.seek(t);used='seek';}
  else { const tl=window.__timelines&&(window.__timelines.main||Object.values(window.__timelines)[0]);
    if(tl){ tl.seek(t); if(tl.pause)tl.pause(); used='__timelines.seek'; } }
  // HyperFrames clip-gating emulate karo: render mein data-start/data-duration wala clip
  // sirf apne time window mein dikhta hai; GSAP seek akela future scenes ko ghost opacity par chhod deta hai.
  document.querySelectorAll('[data-start][data-duration]').forEach(el=>{
    const s=parseFloat(el.dataset.start), d=parseFloat(el.dataset.duration);
    if(isFinite(s)&&isFinite(d)) el.style.display=(t>=s-0.001&&t<s+d)?'':'none';
  });
  return used; })()`;

// Har frame ka check — page ke andar chalta hai
const CHECK = `(()=>{ const W=${W},H=${H},issues=[];
  const name=el=>{const t=(el.innerText||el.textContent||'').trim().replace(/\\s+/g,' ').slice(0,42);
    return el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(typeof el.className==='string'&&el.className?'.'+el.className.trim().split(/\\s+/).join('.'):'')+' "'+t+'"';};
  const visible=el=>{ const r=el.getBoundingClientRect(); if(r.width<2||r.height<2)return false;
    let n=el; while(n&&n!==document.body){ const cs=getComputedStyle(n);
      if(cs.display==='none'||cs.visibility==='hidden'||parseFloat(cs.opacity)<0.05)return false; n=n.parentElement; }
    return true; };
  // Visible text elements: jinke apne direct text node mein kuch hai
  const texts=[];
  document.querySelectorAll('body *').forEach(el=>{
    if(['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName))return;
    const direct=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>0);
    if(!direct||!visible(el))return;
    const r=el.getBoundingClientRect();
    texts.push({el,r,name:name(el),text:(el.innerText||'').trim()});
  });
  // (e) khaali frame
  const sceneEls=[...document.querySelectorAll('.scene,.clip,[data-start]')];
  const anySceneVisible=sceneEls.some(el=>visible(el));
  if(texts.length<=2) issues.push('KHAAli FRAME: sirf '+texts.length+' visible text element (badge/topic ke alawa kuch nahi)');
  else if(sceneEls.length&&!anySceneVisible) issues.push('KHAAli FRAME: koi .scene/.clip visible nahi (sab display none / opacity 0)');
  // (a) subtitle safe-zone 65-72% (tolerance ±2% => 63-74%)
  const isCap=el=>{ if(/^(caption|subtitle)$/i.test(el.id||''))return true;
    const toks=(typeof el.className==='string'?el.className:'').toLowerCase().split(/\\s+/);
    return toks.some(t=>t==='caption'||t==='subtitle'||t==='cap'); };
  const caps=texts.filter(t=>isCap(t.el)||t.el.closest('#caption,.caption,.subtitle,#subtitle'));
  const capRoots=[...new Set(caps.map(t=>t.el.closest('#caption,.caption,.subtitle,#subtitle')||t.el))];
  if(!capRoots.length) issues.push('SUBTITLE MILA NAHI: koi visible caption/subtitle element nahi');
  for(const c of capRoots){ const r=c.getBoundingClientRect(), pct=r.top/H*100;
    if(pct<63||pct>74) issues.push('SUBTITLE SAFE-ZONE BAHAR: '+name(c)+' top='+pct.toFixed(1)+'% (chahiye 65-72%, tolerance ±2% => 63-74%)'); }
  // (b) frame se kata text
  for(const t of texts){ const r=t.r;
    if(r.left<-4||r.right>W+4||r.top<-4||r.bottom>H+4)
      issues.push('TEXT FRAME SE KATA: '+t.name+' box l='+Math.round(r.left)+' r='+Math.round(r.right)+' t='+Math.round(r.top)+' b='+Math.round(r.bottom)+' (frame '+W+'x'+H+')'); }
  // (c) TEXT-TEXT OVERLAP (parent-child chhod kar)
  const capSet=new Set(); capRoots.forEach(c=>{capSet.add(c);c.querySelectorAll('*').forEach(x=>capSet.add(x));});
  let overlaps=0; const seenPair=new Set();
  const textSet=new Set(texts.map(t=>t.el));
  const topText=el=>{let n=el;while(n.parentElement&&textSet.has(n.parentElement))n=n.parentElement;return n;};
  for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++){
    const a=texts[i],b=texts[j];
    if(a.el.contains(b.el)||b.el.contains(a.el))continue;
    const pk=[topText(a.el),topText(b.el)].map(e=>texts.findIndex(t=>t.el===e)).sort((x,y)=>x-y).join('-');
    if(seenPair.has(pk))continue;
    const ow=Math.min(a.r.right,b.r.right)-Math.max(a.r.left,b.r.left);
    const oh=Math.min(a.r.bottom,b.r.bottom)-Math.max(a.r.top,b.r.top);
    if(ow>3&&oh>3){ const area=ow*oh, smaller=Math.min(a.r.width*a.r.height,b.r.width*b.r.height);
      if(area>smaller*0.01){ overlaps++; seenPair.add(pk);
        const behindCap=(capSet.has(a.el)!==capSet.has(b.el));
        if(overlaps<=12) issues.push((behindCap?'SUBTITLE KE PEECHE/UPAR TEXT (text-on-text): ':'TEXT-TEXT OVERLAP: ')
          +a.name+'  <->  '+b.name+'  overlap '+Math.round(ow)+'x'+Math.round(oh)+'px'); } }
  }
  if(overlaps>12) issues.push('TEXT-TEXT OVERLAP: aur '+(overlaps-12)+' jode (kul '+overlaps+')');
  // (f) footer + (g) code-text leak
  const allText=texts.map(t=>t.text).join(' | ').toUpperCase();
  // Boss order 22 Dec 2026 dobara confirm: "ye mat likhna kisi me" — teeno style mein footer band.
  // Normalized check: case/spacing/bullet/line-break/split-span variant bhi pakde.
  const norm=allText.replace(/[^A-Z0-9]/g,'');
  const footerEl=texts.find(t=>/footer/i.test((t.el.id||'')+' '+(typeof t.el.className==='string'?t.el.className:''))&&/HINDI\s*MEIN/i.test(t.text));
  if((norm.includes('CYBERSECURITY')&&norm.includes('HINDIMEIN'))||footerEl)
    issues.push('FOOTER MILA: "CYBER SECURITY ... HINDI MEIN" — ye footer kabhi nahi aana chahiye (teeno style mein band, Boss order)');
  for(const pat of ['{{','undefined','NaN','[object','data-d','<div'])
    for(const t of texts) if(t.text.includes(pat)){ issues.push('CODE-TEXT LEAK: "'+pat+'" dikh raha hai '+t.name); break; }
  return issues; })()`;

// ---- Visual presence + asal motion signature ----
// Khaali visual pakadne ke liye: .visual root (ya fallback middle-band svg/img/canvas),
// uska size, effective opacity aur andar ke painted elements.
// Asal motion pakadne ke liye: andar ke elements ki position/size/text/dash/clip
// visual root ke RELATIVE naapi jati hai — poora icon slide/float kare toh relative
// signature nahi badlegi (static icon FAIL), terminal scroll / line draw / checklist
// tick / badge pop jaisi andar ki motion badlegi (PASS ki taraf).
const VISUAL = `(()=>{ const W=${W},H=${H};
  const effOpacity=el=>{ let o=1,n=el;
    while(n&&n!==document.documentElement){ const cs=getComputedStyle(n);
      if(cs.display==='none'||cs.visibility==='hidden')return 0;
      const v=parseFloat(cs.opacity); if(isFinite(v))o*=v; n=n.parentElement; }
    return o; };
  const bgLum=()=>{ for(const el of [document.querySelector('#root'),document.body,document.documentElement]){
      if(!el)continue; const bg=getComputedStyle(el).backgroundColor;
      const m=bg.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
      if(m&&(!m[4]||parseFloat(m[4])>0.05))
        return (0.2126*m[1]+0.7152*m[2]+0.0722*m[3])/255; }
    return null; };
  let roots=[...document.querySelectorAll('.visual')];
  if(!roots.length) roots=[...document.querySelectorAll('svg,img,canvas')].filter(el=>{
    const r=el.getBoundingClientRect(), cy=(r.top+r.bottom)/2;
    return cy>H*0.14&&cy<H*0.66&&r.width>W*0.15&&r.height>H*0.06; });
  const cands=roots.map(el=>({el,r:el.getBoundingClientRect(),o:effOpacity(el)}))
    .filter(c=>c.r.width>=8&&c.r.height>=8)
    .sort((a,b)=>(b.r.width*b.r.height*b.o)-(a.r.width*a.r.height*a.o));
  const top=cands[0];
  if(!top) return {present:false,bgLum:bgLum(),reason:'koi .visual / middle-band graphic element nahi'};
  const {el:root,r:rr,o:rootOpacity}=top;
  const desc=[];
  root.querySelectorAll('*').forEach(el=>{
    if(['SCRIPT','STYLE','NOSCRIPT','DEFS','TITLE','DESC'].includes(el.tagName))return;
    const r=el.getBoundingClientRect();
    if(r.width<4||r.height<4)return;
    const o=effOpacity(el); if(o<0.08)return;
    const cs=getComputedStyle(el);
    const direct=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>0);
    desc.push({el,r,o,cs,text:direct?(el.textContent||'').trim().replace(/\\s+/g,' ').slice(0,60):''});
  });
  let bbox=null;
  if(desc.length){ bbox={l:Math.min(...desc.map(d=>d.r.left)),t:Math.min(...desc.map(d=>d.r.top)),
    r:Math.max(...desc.map(d=>d.r.right)),b:Math.max(...desc.map(d=>d.r.bottom))}; }
  const signature=desc.slice(0,300).map(d=>({
    k:d.el.tagName.toLowerCase()+'.'+(typeof d.el.className==='string'?d.el.className:(d.el.className?.baseVal||'')),
    x:Math.round((d.r.left-rr.left)*10)/10, y:Math.round((d.r.top-rr.top)*10)/10,
    w:Math.round(d.r.width*10)/10, h:Math.round(d.r.height*10)/10,
    o:Math.round(d.o*100)/100, text:d.text,
    dash:d.cs.strokeDashoffset||'', clip:d.cs.clipPath||'', tr:d.cs.transform||''}));
  return {present:true,bgLum:bgLum(),rootOpacity:Math.round(rootOpacity*100)/100,
    areaPct:Math.round(rr.width*rr.height/(W*H)*1000)/10,
    descCount:desc.length,
    coverPct:bbox?Math.round((bbox.r-bbox.l)*(bbox.b-bbox.t)/(rr.width*rr.height)*1000)/10:0,
    signature};
})()`;

function visualIssues(v, label) {
  if (!v || !v.present) return [`KHAAli VISUAL (${label}): beech ka visual gayab hai — ${v?.reason || 'visual mila nahi'}`];
  const out = [];
  if (v.rootOpacity < 0.35) out.push(`KHAAli VISUAL (${label}): visual opacity sirf ${v.rootOpacity} hai, frame khaali dikhega`);
  if (v.areaPct < 6) out.push(`KHAAli VISUAL (${label}): visual frame ka sirf ${v.areaPct}% hai, bada full-frame visual chahiye`);
  if (v.descCount < 3 || v.coverPct < 20)
    out.push(`KHAAli VISUAL (${label}): visual ke andar painted elements ${v.descCount}, coverage ${v.coverPct}% — beech khaali hai`);
  return out;
}

// Do signature compare: geometric/text/dash/clip badlav = asal motion.
// Sirf opacity badle toh fade-only. Poora container float kare toh relative signature same.
function motionBetween(a, b) {
  if (!a?.signature || !b?.signature) return { changed: 0, fadeOnly: 0, movement: 0 };
  let changed = 0, fadeOnly = 0, movement = 0;
  const n = Math.min(a.signature.length, b.signature.length);
  for (let i = 0; i < n; i++) {
    const x = a.signature[i], y = b.signature[i];
    const geo = Math.abs(x.x - y.x) + Math.abs(x.y - y.y) + Math.abs(x.w - y.w) + Math.abs(x.h - y.h);
    const other = x.text !== y.text || x.dash !== y.dash || x.clip !== y.clip;
    if (geo > 3 || other) { changed++; movement += geo; }
    else if (Math.abs(x.o - y.o) > 0.15) fadeOnly++;
  }
  if (a.signature.length !== b.signature.length) changed += Math.abs(a.signature.length - b.signature.length);
  return { changed, fadeOnly, movement: Math.round(movement) };
}

// Visual entrance delay: scene shuru hone ke 0.15s se zyada baad visual aaye toh
// boundary frame khaali dikhta hai (GitLab ~30s / Fake MCP ~300s defect — DOM seek par
// visual present dikhta tha, asal render mein gayab tha). GSAP timeline se har .visual
// tween ka start scene start se naapo; delay zyada toh FAIL. Visual shuru se dikhe,
// motion uske andar ho.
const VISUAL_DELAYS = startsArr => `(()=>{ const starts=${JSON.stringify(startsArr)};
  const tl=window.__timelines&&(window.__timelines.main||Object.values(window.__timelines)[0]);
  if(!tl||typeof tl.getChildren!=='function')return null;
  const out={};
  for(const ch of tl.getChildren(true,true,true)){
    if(typeof ch.targets!=='function'||typeof ch.startTime!=='function')continue;
    for(const tg of ch.targets()){
      if(!tg||!tg.classList||!tg.classList.contains('visual'))continue;
      const scene=tg.closest('.scene,.clip,[data-start]');
      const ss=scene?parseFloat(scene.dataset.start):NaN;
      if(!isFinite(ss))continue;
      const idx=starts.findIndex(x=>Math.abs(x-ss)<0.05);
      if(idx<0)continue;
      const delay=ch.startTime()-ss;
      if(out[idx]===undefined||delay<out[idx])out[idx]=Math.round(delay*100)/100;
    }
  }
  return out; })()`;

const totalScenes = starts.length;
// Scene-level fix: --scene 12,13 (1-based) ya --time 300 (us second wala scene)
let sceneSel = null;
if (flag('--scene')) sceneSel = flag('--scene').split(',').map(x => parseInt(x, 10) - 1).filter(i => i >= 0 && i < totalScenes);
else if (flag('--time') !== undefined) { const tt = parseFloat(flag('--time')); const idx = starts.findIndex((st, i) => tt >= st && tt < st + (durs[i] || 0)); sceneSel = idx >= 0 ? [idx] : []; }
if (sceneSel && !sceneSel.length) { console.error('QA ERROR: --scene/--time se koi scene nahi mila (total scenes ' + totalScenes + ')'); process.exit(2); }
const upto = FIRST3 ? Math.min(3, totalScenes) : totalScenes;
const sceneList = sceneSel || Array.from({ length: upto }, (_, i) => i);
console.log(`AIVI QA: ${DIR}`);
console.log(`frame ${W}x${H} | time API: ${api} | timings: ${timingSource} | scenes: ${totalScenes}${FIRST3 ? ` (sirf pehle ${upto} check --first3)` : ''} | subtitle band 65-72% (tolerance ±2%)`);
let failScenes = 0;
let firstBgLum = null;
const visualDelays = await ev(VISUAL_DELAYS(starts)).catch(() => null);
for (const i of sceneList) {
  const dur = durs[i] || 1;
  // Teen sample: scene shuru+0.2s (boundary khaali frame yahin pakda jata hai —
  // Fake MCP ~300s / GitLab ~30s wala defect sirf 85% sample se choot gaya tha),
  // beech 45% aur aakhir 85%. Motion beech->aakhir naapi jati hai (entrance ke baad ki asal motion).
  const samples = [
    { label: 'shuru+0.2s', t: starts[i] + Math.min(0.2, dur * 0.2) },
    { label: 'beech', t: starts[i] + dur * 0.45 },
    { label: 'aakhir', t: starts[i] + dur * 0.85 },
  ];
  let issues = [];
  const visuals = [];
  try {
    for (const sm of samples) {
      await ev(SEEK(sm.t.toFixed(3)));
      await sleep(60);
      const v = await ev(VISUAL);
      visuals.push(v);
      if (firstBgLum === null && v && v.bgLum !== null && v.bgLum !== undefined) firstBgLum = v.bgLum;
      issues.push(...visualIssues(v, `${sm.label} t=${sm.t.toFixed(1)}s`));
    }
    issues.push(...await ev(CHECK));
    const delay = visualDelays ? visualDelays[i] : undefined;
    if (delay !== undefined && delay > 0.15)
      issues.push(`KHAAli VISUAL (entrance delay): visual scene shuru ke ${delay}s baad aata hai — boundary frame khaali dikhega (GitLab 30s/Fake MCP 300s defect). Visual scene shuru se dikhe, motion andar ho`);
    const mot = motionBetween(visuals[1], visuals[2]);
    if (mot.changed < 2 && mot.movement < 30) {
      issues.push(mot.fadeOnly > 0
        ? `ANIMATION LEVEL FAIL: sirf fade-in/out hai (opacity badli, andar ki motion nahi) — asal motion chahiye (terminal scroll, line draw, checklist tick, badge pop jaisa)`
        : `ANIMATION LEVEL FAIL: static/ruka hua visual hai (beech->aakhir andar ke ${mot.changed} element badle, movement ${mot.movement}px) — static icon band, asal motion chahiye`);
    }
  } catch (e) { issues = ['QA check error: ' + e.message]; }
  const t = samples[2].t;
  if (issues.length) { failScenes++; console.log(`scene ${i + 1}/${totalScenes} t=${t.toFixed(1)}s FAIL`); [...new Set(issues)].forEach(x => console.log('   - ' + x)); }
  else console.log(`scene ${i + 1}/${totalScenes} t=${t.toFixed(1)}s PASS`);
}
const tc = templateCheck();
console.log(tc.msg);
// 3-style: declaration lazmi + palette match (cream=halka background, dark-neon=dark background)
let styleOk = true;
if (!styleDecl.style) {
  styleOk = false;
  console.log('style check FAIL — style declaration nahi mili (root/body par data-style="cream|dark-neon|diagram" ya style.json lazmi hai); content ke hisaab se style choice likhe bina render band');
} else if (styleDecl.style === 'cream' && firstBgLum !== null && firstBgLum < 0.55) {
  styleOk = false;
  console.log(`style check FAIL — declared cream (${styleDecl.src}) lekin background dark hai (luminance ${firstBgLum.toFixed(2)}), style-content/palette match nahi`);
} else if (styleDecl.style === 'dark-neon' && firstBgLum !== null && firstBgLum > 0.35) {
  styleOk = false;
  console.log(`style check FAIL — declared dark-neon (${styleDecl.src}) lekin background halka hai (luminance ${firstBgLum.toFixed(2)}), style-content/palette match nahi`);
} else {
  console.log(`style check PASS — declared ${styleDecl.style} (${styleDecl.src})${firstBgLum !== null ? `, background luminance ${firstBgLum.toFixed(2)}` : ''}; content match Final Check dekhega`);
}
const ok = failScenes === 0 && tc.status === 'PASS' && styleOk;
console.log(ok ? `QA RESULT: PASS (${sceneList.length} scene pass, template + style pass) — render ho sakta hai`
               : `QA RESULT: FAIL (${failScenes}/${sceneList.length} scene fail${tc.status !== 'PASS' ? ' + template' : ''}${!styleOk ? ' + style' : ''}) — RENDER BAND, pehle fix karo`);
bws.close(); chrome.kill(); server.close();
process.exit(ok ? 0 : 1);
