#!/usr/bin/env node
// AIVI DARKNET — automatic QA gate before rendering (our own code, no third-party/repo code).
// Boss order: text over text is the biggest defect. QA FAIL = NO render.
// ALL UPDATE 22 Dec 2026 (from Final Check): static icon / frozen / fade-in-only scenes FAIL,
// catch an empty visual at every sample (start+0.2s, middle, end); 3-style declaration is mandatory.
// Usage: node aivi-qa.mjs <scene-dir> [--width 1080 --height 1920] [--first3] [--scene 12 | --scene 12,13] [--time 300]
// Scene-level fix (Boss, 22 Dec 2026): whatever timestamp/scene Final Check rejects at,
// check only that scene with --scene/--time; never re-render the whole video.
// Exit: 0 = everything PASS, 1 = QA FAIL, 2 = setup error (rendering stops on either non-zero).
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';

const args = process.argv.slice(2);
const flag = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const dirArg = args.find(a => !a.startsWith('--') && a !== flag('--width') && a !== flag('--height') && a !== flag('--scene') && a !== flag('--time'));
const W = parseInt(flag('--width', '1080'), 10), H = parseInt(flag('--height', '1920'), 10);
const FIRST3 = args.includes('--first3');
if (!dirArg) { console.error('Usage: node aivi-qa.mjs <scene-dir> [--width 1080 --height 1920] [--first3] [--scene 12,13] [--time 300]'); process.exit(2); }
const DIR = path.resolve(dirArg);
if (!fs.existsSync(path.join(DIR, 'index.html'))) { console.error('QA ERROR: index.html not found:', DIR); process.exit(2); }
const sleep = ms => new Promise(r => setTimeout(r, ms));
const readJson = n => { try { return JSON.parse(fs.readFileSync(path.join(DIR, n), 'utf8')); } catch { return null; } };

// ---- Scene timings: timings.json > scenes.json > DOM data-start (from the page) > kinds split evenly ----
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

// ---- Template/kind repeat check (if data exists; if not, SKIP, not PASS) ----
function templateCheck() {
  let kinds = null, src = '';
  if (Array.isArray(kindsJson) && kindsJson.length) { kinds = kindsJson.map(k => typeof k === 'string' ? k : (k.kind || k.template || k.type)); src = 'kinds.json'; }
  else if (Array.isArray(scenesJson) && scenesJson.some(s => s && (s.kind || s.template))) { kinds = scenesJson.map(s => s.kind || s.template); src = 'scenes.json kind/template'; }
  else if (Array.isArray(timings?.kinds)) { kinds = timings.kinds; src = 'timings.json kinds'; }
  if (!kinds || kinds.some(k => !k)) return { status: 'FAIL', msg: 'template check FAIL — no data (kinds.json / scenes.json kind field not found); no render until template max 2 is verified' };
  const count = {}; kinds.forEach(k => count[k] = (count[k] || 0) + 1);
  const over = Object.entries(count).filter(([, c]) => c > 2);
  return over.length
    ? { status: 'FAIL', msg: `template repeat FAIL (${src}): one kind max 2 times, the ones over — ` + over.map(([k, c]) => `${k} x${c}`).join(', ') }
    : { status: 'PASS', msg: `template repeat PASS (${src}): ` + Object.entries(count).map(([k, c]) => `${k} x${c}`).join(', ') };
}

// ---- 3-style declaration check (Boss lock 22 Dec 2026) ----
// The Script Writer writes the style choice into the scene: data-style= on root/body"cream|dark-neon|diagram"
// or style.json {"style":"..."} / style.txt in the scene dir. No declaration = QA FAIL.
// Final Check verifies the match with the content; QA catches the declaration + background palette match.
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
// Fix 22 Dec 2026: this used to depend on the `find /hf-cache-aivi/chrome ...` shell command,
// which failed in queue runs (every qa-*.log said 'Chrome headless not found') even though Chrome
// was actually present. Now a direct path/glob check (fs.readdirSync) — no find at all.
function isExecFile(p) {
  try { fs.accessSync(p, fs.constants.X_OK); return fs.statSync(p).isFile(); } catch { return false; }
}
function globChrome(root) {
  // root/chrome-headless-shell/<version>/chrome-headless-shell-linux64/chrome-headless-shell
  // and layouts like root/chrome/<version>/chrome-linux64/chrome, any version.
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
  // chrome-headless-shell first, then the newest version (reverse path sort)
  hits.sort((a, b) =>
    (path.basename(b) === 'chrome-headless-shell') - (path.basename(a) === 'chrome-headless-shell')
    || b.localeCompare(a));
  return hits[0] || null;
}
function findChrome() {
  if (process.env.CHROME_BIN && isExecFile(process.env.CHROME_BIN)) return process.env.CHROME_BIN;
  // Confirmed known path (verified 22 Dec 2026) — first of all, no searching
  const known = '/hf-cache-aivi/chrome/chrome-headless-shell/linux-158.0.8127.107/chrome-headless-shell-linux64/chrome-headless-shell';
  if (isExecFile(known)) return known;
  // Glob in the known cache roots (still found if the version changes)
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
if (!chromeBin) { console.error('QA ERROR: Chrome headless not found (set CHROME_BIN)'); process.exit(2); }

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
  chrome.on('exit', () => { clearTimeout(to); reject(new Error('Chrome exited: ' + buf.slice(-300))); });
}).catch(e => { console.error('QA ERROR:', e.message); server.close(); process.exit(2); });

// Create the page target over the browser-level WS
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
  if (m.method === 'Fetch.requestPaused') { // the scene's GSAP CDN request -> local copy (QA offline, scene file unchanged)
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

// Wait for the time API: renderAt / __renderAt / seek / GSAP __timelines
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
  console.log('  no time API found at all (no renderAt/__renderAt/seek/__timelines) — frames cannot be checked, no false PASS. Rendering stopped.');
  console.log('  page state:', dbg);
  if (pageErrors.length) console.log('  page JS errors:', [...new Set(pageErrors)].slice(0, 3).join(' | ').slice(0, 500));
  bws.close(); chrome.kill(); server.close(); process.exit(1);
}

// Timings fallback: DOM clips data-start/data-duration, otherwise split evenly by kinds/scenes count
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
  if (n > 0 && total > 0) { const step = total / n; starts = Array.from({ length: n }, (_, i) => i * step); durs = Array(n).fill(step); timingSource = `kinds/scenes count (${n}) x timeline total ${total.toFixed(1)}s split evenly (approx)`; }
}
if (!starts) {
  console.log(`QA FAIL: ${DIR}`);
  console.log('  no scene timings found at all (no timings.json/scenes.json/DOM data-start/kinds) — no false PASS. Rendering stopped.');
  bws.close(); chrome.kill(); server.close(); process.exit(1);
}

const SEEK = t => `(()=>{ const t=${t}; let used=null;
  if(typeof window.renderAt==='function'){window.renderAt(t);used='renderAt';}
  else if(typeof window.__renderAt==='function'){window.__renderAt(t);used='__renderAt';}
  else if(typeof window.seek==='function'){window.seek(t);used='seek';}
  else { const tl=window.__timelines&&(window.__timelines.main||Object.values(window.__timelines)[0]);
    if(tl){ tl.seek(t); if(tl.pause)tl.pause(); used='__timelines.seek'; } }
  // Emulate HyperFrames clip-gating: in the render, a clip with data-start/data-duration
  // shows only inside its own time window; a GSAP seek alone leaves future scenes at ghost opacity.
  document.querySelectorAll('[data-start][data-duration]').forEach(el=>{
    const s=parseFloat(el.dataset.start), d=parseFloat(el.dataset.duration);
    if(isFinite(s)&&isFinite(d)) el.style.display=(t>=s-0.001&&t<s+d)?'':'none';
  });
  return used; })()`;

// Per-frame check — runs inside the page
const CHECK = `(()=>{ const W=${W},H=${H},issues=[];
  const name=el=>{const t=(el.innerText||el.textContent||'').trim().replace(/\\s+/g,' ').slice(0,42);
    return el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(typeof el.className==='string'&&el.className?'.'+el.className.trim().split(/\\s+/).join('.'):'')+' "'+t+'"';};
  const visible=el=>{ const r=el.getBoundingClientRect(); if(r.width<2||r.height<2)return false;
    let n=el; while(n&&n!==document.body){ const cs=getComputedStyle(n);
      if(cs.display==='none'||cs.visibility==='hidden'||parseFloat(cs.opacity)<0.05)return false; n=n.parentElement; }
    return true; };
  // Visible text elements: those with something in their own direct text node
  const texts=[];
  document.querySelectorAll('body *').forEach(el=>{
    if(['SCRIPT','STYLE','NOSCRIPT'].includes(el.tagName))return;
    const direct=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim().length>0);
    if(!direct||!visible(el))return;
    const r=el.getBoundingClientRect();
    texts.push({el,r,name:name(el),text:(el.innerText||'').trim()});
  });
  // (e) empty frame
  const sceneEls=[...document.querySelectorAll('.scene,.clip,[data-start]')];
  const anySceneVisible=sceneEls.some(el=>visible(el));
  if(texts.length<=2) issues.push('EMPTY FRAME: only '+texts.length+' visible text elements (nothing besides badge/topic)');
  else if(sceneEls.length&&!anySceneVisible) issues.push('EMPTY FRAME: no .scene/.clip visible (all display none / opacity 0)');
  // (a) subtitle safe-zone 65-72% (tolerance ±2% => 63-74%)
  const isCap=el=>{ if(/^(caption|subtitle)$/i.test(el.id||''))return true;
    const toks=(typeof el.className==='string'?el.className:'').toLowerCase().split(/\\s+/);
    return toks.some(t=>t==='caption'||t==='subtitle'||t==='cap'); };
  const caps=texts.filter(t=>isCap(t.el)||t.el.closest('#caption,.caption,.subtitle,#subtitle'));
  const capRoots=[...new Set(caps.map(t=>t.el.closest('#caption,.caption,.subtitle,#subtitle')||t.el))];
  if(!capRoots.length) issues.push('SUBTITLE NOT FOUND: no visible caption/subtitle element');
  for(const c of capRoots){ const r=c.getBoundingClientRect(), pct=r.top/H*100;
    if(pct<63||pct>74) issues.push('SUBTITLE OUTSIDE SAFE-ZONE: '+name(c)+' top='+pct.toFixed(1)+'% (needs 65-72%, tolerance ±2% => 63-74%)'); }
  // (b) text cut off by the frame
  for(const t of texts){ const r=t.r;
    if(r.left<-4||r.right>W+4||r.top<-4||r.bottom>H+4)
      issues.push('TEXT CUT OFF BY FRAME: '+t.name+' box l='+Math.round(r.left)+' r='+Math.round(r.right)+' t='+Math.round(r.top)+' b='+Math.round(r.bottom)+' (frame '+W+'x'+H+')'); }
  // (c) TEXT-TEXT OVERLAP (excluding parent-child)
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
        if(overlaps<=12) issues.push((behindCap?'TEXT BEHIND/OVER SUBTITLE (text-on-text): ':'TEXT-TEXT OVERLAP: ')
          +a.name+'  <->  '+b.name+'  overlap '+Math.round(ow)+'x'+Math.round(oh)+'px'); } }
  }
  if(overlaps>12) issues.push('TEXT-TEXT OVERLAP: '+(overlaps-12)+' more pairs ('+overlaps+' total)');
  // (f) footer + (g) code-text leak
  const allText=texts.map(t=>t.text).join(' | ').toUpperCase();
  // Boss order reconfirmed 22 Dec 2026: "do not write this anywhere" — the footer is banned in all three styles.
  // Normalized check: catches case/spacing/bullet/line-break/split-span variants too.
  const norm=allText.replace(/[^A-Z0-9]/g,'');
  const footerEl=texts.find(t=>/footer/i.test((t.el.id||'')+' '+(typeof t.el.className==='string'?t.el.className:''))&&/HINDI\s*MEIN/i.test(t.text));
  if((norm.includes('CYBERSECURITY')&&norm.includes('HINDIMEIN'))||footerEl)
    issues.push('FOOTER FOUND: "CYBER SECURITY ... HINDI MEIN" — this footer must never appear (banned in all three styles, Boss order)');
  for(const pat of ['{{','undefined','NaN','[object','data-d','<div'])
    for(const t of texts) if(t.text.includes(pat)){ issues.push('CODE-TEXT LEAK: "'+pat+'" is showing in '+t.name); break; }
  return issues; })()`;

// ---- Visual presence + real motion signature ----
// To catch an empty visual: the .visual root (or fallback middle-band svg/img/canvas),
// its size, effective opacity and the painted elements inside.
// To catch real motion: the position/size/text/dash/clip of the elements inside
// is measured RELATIVE to the visual root — if the whole icon slides/floats, the relative
// signature does not change (static icon FAIL), while a terminal scroll / line draw / checklist
// tick / badge pop style inner motion does change it (towards PASS).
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
  if(!top) return {present:false,bgLum:bgLum(),reason:'no .visual / middle-band graphic element'};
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
  if (!v || !v.present) return [`EMPTY VISUAL (${label}): the middle visual is missing — ${v?.reason || 'visual not found'}`];
  const out = [];
  if (v.rootOpacity < 0.35) out.push(`EMPTY VISUAL (${label}): visual opacity is only ${v.rootOpacity}, the frame will look empty`);
  if (v.areaPct < 6) out.push(`EMPTY VISUAL (${label}): the visual is only ${v.areaPct}% of the frame; a big full-frame visual is required`);
  if (v.descCount < 3 || v.coverPct < 20)
    out.push(`EMPTY VISUAL (${label}): painted elements inside the visual ${v.descCount}, coverage ${v.coverPct}% — the middle is empty`);
  return out;
}

// Compare two signatures: geometric/text/dash/clip change = real motion.
// Opacity-only change = fade-only. If the whole container floats, the relative signature stays the same.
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

// Visual entrance delay: if the visual arrives more than 0.15s after the scene starts,
// the boundary frame looks empty (GitLab ~30s / Fake MCP ~300s defect — on a DOM seek the
// visual looked present, but was missing in the real render). From the GSAP timeline, measure every .visual
// tween's start against the scene start; too much delay = FAIL. The visual must show from the start,
// with the motion inside it.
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
// Scene-level fix: --scene 12,13 (1-based) or --time 300 (the scene at that second)
let sceneSel = null;
if (flag('--scene')) sceneSel = flag('--scene').split(',').map(x => parseInt(x, 10) - 1).filter(i => i >= 0 && i < totalScenes);
else if (flag('--time') !== undefined) { const tt = parseFloat(flag('--time')); const idx = starts.findIndex((st, i) => tt >= st && tt < st + (durs[i] || 0)); sceneSel = idx >= 0 ? [idx] : []; }
if (sceneSel && !sceneSel.length) { console.error('QA ERROR: no scene found for --scene/--time (total scenes ' + totalScenes + ')'); process.exit(2); }
const upto = FIRST3 ? Math.min(3, totalScenes) : totalScenes;
const sceneList = sceneSel || Array.from({ length: upto }, (_, i) => i);
console.log(`AIVI QA: ${DIR}`);
console.log(`frame ${W}x${H} | time API: ${api} | timings: ${timingSource} | scenes: ${totalScenes}${FIRST3 ? ` (checking only the first ${upto} --first3)` : ''} | subtitle band 65-72% (tolerance ±2%)`);
let failScenes = 0;
let firstBgLum = null;
const visualDelays = await ev(VISUAL_DELAYS(starts)).catch(() => null);
for (const i of sceneList) {
  const dur = durs[i] || 1;
  // Three samples: scene start+0.2s (the empty boundary frame is caught here —
  // the Fake MCP ~300s / GitLab ~30s defect slipped past an 85%-only sample),
  // middle 45% and end 85%. Motion is measured middle->end (the real motion after the entrance).
  const samples = [
    { label: 'start+0.2s', t: starts[i] + Math.min(0.2, dur * 0.2) },
    { label: 'middle', t: starts[i] + dur * 0.45 },
    { label: 'end', t: starts[i] + dur * 0.85 },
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
      issues.push(`EMPTY VISUAL (entrance delay): the visual arrives ${delay}s after the scene starts — the boundary frame will look empty (GitLab 30s/Fake MCP 300s defect). The visual must show from the scene start, with motion inside`);
    const mot = motionBetween(visuals[1], visuals[2]);
    if (mot.changed < 2 && mot.movement < 30) {
      issues.push(mot.fadeOnly > 0
        ? `ANIMATION LEVEL FAIL: fade-in/out only (opacity changed, no inner motion) — real motion is required (like a terminal scroll, line draw, checklist tick, badge pop)`
         : `ANIMATION LEVEL FAIL: static/frozen visual (${mot.changed} inner elements changed middle->end, movement ${mot.movement}px) — no static icons, real motion is required`);
    }
  } catch (e) { issues = ['QA check error: ' + e.message]; }
  const t = samples[2].t;
  if (issues.length) { failScenes++; console.log(`scene ${i + 1}/${totalScenes} t=${t.toFixed(1)}s FAIL`); [...new Set(issues)].forEach(x => console.log('   - ' + x)); }
  else console.log(`scene ${i + 1}/${totalScenes} t=${t.toFixed(1)}s PASS`);
}
const tc = templateCheck();
console.log(tc.msg);
// 3-style: declaration is mandatory + palette match (cream=light background, dark-neon=dark background)
let styleOk = true;
if (!styleDecl.style) {
  styleOk = false;
  console.log('style check FAIL — no style declaration found (data-style="cream|dark-neon|diagram" on root/body or style.json is mandatory); no render until the style choice for the content is written down');
} else if (styleDecl.style === 'cream' && firstBgLum !== null && firstBgLum < 0.55) {
  styleOk = false;
  console.log(`style check FAIL — declared cream (${styleDecl.src}) but the background is dark (luminance ${firstBgLum.toFixed(2)}), no style-content/palette match`);
} else if (styleDecl.style === 'dark-neon' && firstBgLum !== null && firstBgLum > 0.35) {
  styleOk = false;
  console.log(`style check FAIL — declared dark-neon (${styleDecl.src}) but the background is light (luminance ${firstBgLum.toFixed(2)}), no style-content/palette match`);
} else {
  console.log(`style check PASS — declared ${styleDecl.style} (${styleDecl.src})${firstBgLum !== null ? `, background luminance ${firstBgLum.toFixed(2)}` : ''}; Final Check will verify the content match`);
}
const ok = failScenes === 0 && tc.status === 'PASS' && styleOk;
console.log(ok ? `QA RESULT: PASS (${sceneList.length} scenes pass, template + style pass) — rendering may proceed`
               : `QA RESULT: FAIL (${failScenes}/${sceneList.length} scenes fail${tc.status !== 'PASS' ? ' + template' : ''}${!styleOk ? ' + style' : ''}) — RENDER STOPPED, fix first`);
bws.close(); chrome.kill(); server.close();
process.exit(ok ? 0 : 1);
