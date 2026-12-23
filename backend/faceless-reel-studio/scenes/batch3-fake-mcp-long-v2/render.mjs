// Render landscape frames via Chrome CDP -> ffmpeg pipe. Args: F0 F1 OUT PORT FPS W H
import { spawn, execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import http from 'node:http';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const timings = JSON.parse(fs.readFileSync(path.join(HERE,'timings.json'),'utf8'));
const TOTAL = timings.total;
const FPS = +(process.argv[6]||24), W = +(process.argv[7]||1280), H = +(process.argv[8]||720);
const FRAMES = Math.ceil(TOTAL*FPS);
const F0 = +process.argv[2]||0, F1 = Math.min(+process.argv[3]||FRAMES, FRAMES);
const OUT = process.argv[4]||'silent.mp4', PORT = +process.argv[5]||9331;
const chromeBin = process.env.CHROME_BIN || '/opt/meta-chromium/chrome';
fs.mkdirSync(path.join(HERE,'.tmp'),{recursive:true});
const chrome = spawn(chromeBin, ['--headless','--disable-gpu-sandbox','--no-sandbox',
  '--use-angle=swiftshader','--remote-debugging-port='+PORT,'--window-size='+W+','+H,
  '--hide-scrollbars','--force-device-scale-factor=1','about:blank'],
  {stdio:'ignore', env:{...process.env, TMPDIR:path.join(HERE,'.tmp')}});
const sleep = ms=>new Promise(r=>setTimeout(r,ms));
let wsUrl;
for(let i=0;i<80;i++){
  try{ const r=await fetch('http://127.0.0.1:'+PORT+'/json/list'); const j=await r.json();
    if(j[0]?.webSocketDebuggerUrl){wsUrl=j[0].webSocketDebuggerUrl;break;} }catch(e){}
  await sleep(400);
}
if(!wsUrl){console.error('chrome CDP not up');process.exit(1);}
const ws=new WebSocket(wsUrl); await new Promise(r=>ws.onopen=r);
let id=0; const pending=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pending.has(m.id)){pending.get(m.id)(m);pending.delete(m.id);}};
const send=(method,params={})=>new Promise(res=>{const i=++id;pending.set(i,res);
  ws.send(JSON.stringify({id:i,method,params}));});
await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false});
const ROOT=path.resolve(HERE,'../../..');
const server=http.createServer((req,res)=>{
  const p=path.join(ROOT,decodeURIComponent(new URL(req.url,'http://x').pathname));
  fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();return;}
    const ct=p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':
      p.endsWith('.ttf')?'font/ttf':'application/octet-stream';
    res.writeHead(200,{'Content-Type':ct}); res.end(d);});});
const httpPort = 8931+PORT-9331;
await new Promise(r=>server.listen(httpPort,'127.0.0.1',r));
const scale = W/1920;
await send('Page.addScriptToEvaluateOnNewDocument',{source:
  `addEventListener('DOMContentLoaded',()=>{document.body.style.transform='scale(${scale})';document.body.style.transformOrigin='top left';})`});
await send('Page.navigate',{url:'http://127.0.0.1:'+httpPort+'/faceless-reel-studio/scenes/batch3-fake-mcp-long-v2/index.html'});
for(let i=0;i<80;i++){
  const r=await send('Runtime.evaluate',{expression:'window.__ready===true',returnByValue:true});
  if(r.result?.result?.value===true)break; await sleep(400);
  if(i===79){console.error('page not ready');process.exit(1);}
}
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate',String(FPS),
  '-i','-','-vf','scale=1920:1080:flags=lanczos','-c:v','libx264','-crf','18','-preset','veryfast',
  '-pix_fmt','yuv420p','-r',String(FPS),path.join(HERE,OUT)],{stdio:['pipe','inherit','inherit']});
const t0=Date.now();
for(let f=F0;f<F1;f++){
  const t=(f/FPS).toFixed(3);
  await send('Runtime.evaluate',{expression:`window.renderAt(${t})`});
  const shot=await send('Page.captureScreenshot',{format:'jpeg',quality:88,captureBeyondViewport:false,clip:{x:0,y:0,width:W,height:H,scale:1}});
  const buf=Buffer.from(shot.result.data,'base64');
  if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  if(f%480===0) console.log(OUT,'frame',f,'/',F1,((Date.now()-t0)/1000).toFixed(0)+'s');
}
ff.stdin.end();
await new Promise(r=>ff.on('close',r));
ws.close(); chrome.kill(); server.close();
console.log('render done',OUT,F1-F0,'frames in',((Date.now()-t0)/1000).toFixed(0),'s');
