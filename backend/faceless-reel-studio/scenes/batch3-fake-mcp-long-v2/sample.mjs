import { spawn } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
import { fileURLToPath } from 'node:url';
const HERE=path.dirname(fileURLToPath(import.meta.url));
const timings=JSON.parse(fs.readFileSync(path.join(HERE,'timings.json'),'utf8'));
const {starts,total}=timings;
const OFFS=[0.01,0.10,0.22,0.36,0.52,0.70,0.88];
const shots=[];
starts.forEach((st,i)=>{const end=i+1<starts.length?starts[i+1]:total;const d=end-st;
  OFFS.forEach(o=>shots.push({t:st+o*d, dur:0}));});
shots.forEach((s,i)=>{s.dur=(i+1<shots.length?shots[i+1].t:total)-s.t;});
fs.mkdirSync(path.join(HERE,'frames-sample'),{recursive:true});
fs.writeFileSync(path.join(HERE,'frames-sample/shots.json'),JSON.stringify(shots));
const W=1280,H=720,PORT=9351;
const chromeBin='/hf-cache-mcp/chrome/chrome-headless-shell/linux-158.0.8127.107/chrome-headless-shell-linux64/chrome-headless-shell';
fs.mkdirSync(path.join(HERE,'.tmp'),{recursive:true});
const chrome=spawn(chromeBin,['--headless','--no-sandbox','--use-angle=swiftshader','--remote-debugging-port='+PORT,'--window-size='+W+','+H,'--hide-scrollbars','--force-device-scale-factor=1','about:blank'],{stdio:'ignore',env:{...process.env,TMPDIR:path.join(HERE,'.tmp')}});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let wsUrl; for(let i=0;i<100;i++){try{const r=await fetch('http://127.0.0.1:'+PORT+'/json/list');const j=await r.json();if(j[0]?.webSocketDebuggerUrl){wsUrl=j[0].webSocketDebuggerUrl;break;}}catch(e){} await sleep(400);}
const ws=new WebSocket(wsUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pending=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id);}};
const send=(method,params={})=>new Promise(res=>{const i=++id;pending.set(i,res);ws.send(JSON.stringify({id:i,method,params}));});
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false});
const ROOT=path.resolve(HERE,'../../..');
const server=http.createServer((req,res)=>{const p=path.join(ROOT,decodeURIComponent(new URL(req.url,'http://x').pathname));
 fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();return;}
 const ct=p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':p.endsWith('.ttf')?'font/ttf':'application/octet-stream';
 res.writeHead(200,{'Content-Type':ct});res.end(d);});});
await new Promise(r=>server.listen(8951,'127.0.0.1',r));
await send('Page.addScriptToEvaluateOnNewDocument',{source:`addEventListener('DOMContentLoaded',()=>{document.body.style.transform='scale(${W/1920})';document.body.style.transformOrigin='top left';})`});
await send('Page.navigate',{url:'http://127.0.0.1:8951/faceless-reel-studio/scenes/batch3-fake-mcp-long-v2/index.html'});
for(let i=0;i<100;i++){const r=await send('Runtime.evaluate',{expression:'window.__ready===true',returnByValue:true});
 if(r.result?.result?.value===true)break; await sleep(400);}
const t0=Date.now();
for(let i=0;i<shots.length;i++){
 const out=path.join(HERE,'frames-sample',`f${String(i).padStart(4,'0')}.jpg`);
 if(fs.existsSync(out)&&fs.statSync(out).size>5000) continue;
 await send('Runtime.evaluate',{expression:`window.renderAt(${shots[i].t.toFixed(3)})`});
 const shot=await send('Page.captureScreenshot',{format:'jpeg',quality:90,captureBeyondViewport:false,clip:{x:0,y:0,width:W,height:H,scale:1}});
 fs.writeFileSync(out,Buffer.from(shot.result.data,'base64'));
 if(i%50===0)console.log('shot',i,'/',shots.length,((Date.now()-t0)/1000).toFixed(0)+'s');
}
ws.close();chrome.kill();server.close();console.log('samples done',shots.length);
