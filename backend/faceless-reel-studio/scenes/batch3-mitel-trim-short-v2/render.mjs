// Render Three.js demo frames via Chrome CDP -> ffmpeg pipe (deterministic seek).
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import http from 'node:http';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const timings = JSON.parse(fs.readFileSync(path.join(HERE,'timings.json'),'utf8'));
const TOTAL = timings.total, FPS = 15, FRAMES = Math.ceil(TOTAL*FPS);
const F0=+process.argv[2]||0, F1=+process.argv[3]||FRAMES, OUT=process.argv[4]||'silent.mp4', PORT=+process.argv[5]||9229;
let chromeBin=''; try{chromeBin=execSync("find /hf-cache-aivi/chrome -name chrome-headless-shell -type f 2>/dev/null | head -1").toString().trim();}catch(e){} if(!chromeBin) chromeBin='/opt/meta-chromium/chrome';
const chrome = spawn(chromeBin, ['--headless','--disable-gpu-sandbox','--no-sandbox',
  '--use-angle=swiftshader','--remote-debugging-port='+PORT,'--window-size=576,1024',
  '--hide-scrollbars','--force-device-scale-factor=1','about:blank'],
  {stdio:'ignore', env:{...process.env, TMPDIR:path.join(HERE,'.tmp')}});
fs.mkdirSync(path.join(HERE,'.tmp'),{recursive:true});
const sleep = ms=>new Promise(r=>setTimeout(r,ms));
let wsUrl;
for(let i=0;i<60;i++){
  try{ const r=await fetch('http://127.0.0.1:'+PORT+'/json/list'); const j=await r.json();
    if(j[0]?.webSocketDebuggerUrl){wsUrl=j[0].webSocketDebuggerUrl;break;} }catch(e){}
  await sleep(500);
}
if(!wsUrl){console.error('chrome CDP not up');process.exit(1);}
const ws=new WebSocket(wsUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pending=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id);}};
const send=(method,params={})=>new Promise(res=>{const i=++id;pending.set(i,res);
  ws.send(JSON.stringify({id:i,method,params}));});
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride',{width:576,height:1024,deviceScaleFactor:1,mobile:false});
const ROOT=path.resolve(HERE,'../../..');
const server=http.createServer((req,res)=>{
  const p=path.join(ROOT,decodeURIComponent(new URL(req.url,'http://x').pathname));
  fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();return;}
    res.writeHead(200,{'Content-Type':p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':'application/octet-stream'});
    res.end(d);});});
await new Promise(r=>server.listen(8931+PORT-9229,'127.0.0.1',r));
await send('Page.addScriptToEvaluateOnNewDocument',{source:"addEventListener('DOMContentLoaded',()=>{document.body.style.transform='scale(0.5333)';document.body.style.transformOrigin='top left';})"});
await send('Page.navigate',{url:'http://127.0.0.1:'+(8931+PORT-9229)+'/faceless-reel-studio/scenes/batch3-mitel-trim-short-v2/index.html'});
for(let i=0;i<80;i++){
  const r=await send('Runtime.evaluate',{expression:'window.__ready===true',returnByValue:true});
  if(r.result?.result?.value===true)break; await sleep(500);
  if(i===79){console.error('page not ready');process.exit(1);}
}
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),
  '-i','-','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast',
  '-pix_fmt','yuv420p','-r','30',path.join(HERE,OUT)],{stdio:['pipe','inherit','inherit']});
for(let f=F0;f<F1;f++){
  const t=(f/FPS).toFixed(3);
  await send('Runtime.evaluate',{expression:`window.renderAt(${t})`});
  const shot=await send('Page.captureScreenshot',{format:'jpeg',quality:90,captureBeyondViewport:false,clip:{x:0,y:0,width:576,height:1024,scale:1}});
  const buf=Buffer.from(shot.result.data,'base64');
  if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  if(f%150===0) console.log('frame',f,'/',FRAMES);
}
ff.stdin.end();
await new Promise(r=>ff.on('close',r));
ws.close(); chrome.kill(); server.close();
console.log('render done', FRAMES,'frames');
