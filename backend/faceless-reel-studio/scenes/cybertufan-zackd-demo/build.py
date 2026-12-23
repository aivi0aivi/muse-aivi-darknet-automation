# -*- coding: utf-8 -*-
"""Cybertufan + Zackd style demo: Three.js dark room, hooded figure, SQL injection."""
import os, subprocess, json, concurrent.futures
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'
S = [
 ("सिर्फ एक लाइन लिखी, और वेबसाइट का डेटाबेस खुल गया!",
  "Ek line likhi, <b>database khul gaya!</b>", "EK LINE.<br><span class='red'>DATABASE KHUL GAYA!</span>"),
 ("इसे कहते हैं एस क्यू एल इंजेक्शन, लॉगिन फॉर्म की सबसे पुरानी गलती।",
  "Ye hai <b>SQL Injection</b>, login form ki galti", "SQL<br><span class='cyan'>INJECTION</span>"),
 ("हैकर यूज़रनेम में कोड घुसाता है, और वेबसाइट उसे कमांड समझ लेती है।",
  "Username mein <b>code ghusaya</b>, website ne command samjha", "LOGIN MEIN<br><span class='red'>CODE GHUSAYA</span>"),
 ("फिर पासवर्ड चेक हुए बिना ही, अंदर का दरवाज़ा खुल जाता है।",
  "Password check hue bina <b>darwaza khul gaya</b>", "ACCESS<br><span class='red'>GRANTED</span>"),
 ("नाम, नंबर, पासवर्ड, सब डेटा बाहर निकल सकता है।",
  "Naam, number, password — <b>sab data bahar</b>", "SAB DATA<br><span class='red'>BAHAR!</span>"),
 ("गलती हैकर की चालाकी से ज़्यादा, वेबसाइट की लापरवाही है।",
  "Galti website ki <b>laparwahi</b> hai", "WEBSITE KI<br><span class='cyan'>LAPARWAHI</span>"),
 ("बचाव आसान है, प्रिपेयर्ड स्टेटमेंट और इनपुट चेक हमेशा लगाओ।",
  "Bachav: <b>prepared statement + input check</b>", "BACHAV<br><span class='cyan'>AASAN HAI</span>"),
 ("साइबर सुरक्षा आसान भाषा में सीखने के लिए, ए आई वी आई डार्कनेट को सब्सक्राइब करो।",
  "<b>AIVI DARKNET</b> ko subscribe karo", "<span class='cyan'>AIVI DARKNET</span>"),
]
def make_voice():
    os.makedirs('audio', exist_ok=True)
    def one(i):
        out = f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out) > 5000: return i,'cached'
        r = subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi',
            '--speed','95','--output',os.path.abspath(out),'--text-stdin'],
            input=S[i][0].encode(), capture_output=True, timeout=180)
        return i, 'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i,st in ex.map(one, range(len(S))): print('voice',i+1,st,flush=True)
    durs=[]
    for i in range(len(S)):
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',
                          f'audio/s{i+1:02d}.mp3'],capture_output=True,text=True)
        durs.append(float(r.stdout.strip()))
    starts,t=[],0.0
    for d in durs: starts.append(round(t,3)); t+=d+0.25
    total=round(t+0.6,3)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    print('total',total); return starts,durs,total

def build_html(starts,durs,total):
    caps=json.dumps([s[1] for s in S]); titles=json.dumps([s[2] for s in S])
    html = TEMPLATE.replace('__STARTS__',json.dumps(starts)).replace('__DURS__',json.dumps(durs))\
        .replace('__TOTAL__',str(total)).replace('__CAPS__',caps).replace('__TITLES__',titles)
    open('index.html','w').write(html); print('html built')

def mix_audio(starts,total):
    inputs,filters=[],[]
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n=len(starts)
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.10,atrim=0:{total:.2f}[mus]')
    whoosh=[starts[0]+0.2,starts[2],starts[3],starts[6]]
    for j,wt in enumerate(whoosh):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.35,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),
        '-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

TEMPLATE = r"""<!doctype html><html><head><meta charset="UTF-8">
<style>
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#010208;font-family:SansB,sans-serif}
#gl{position:absolute;inset:0}
#vignette{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(0,0,5,.75) 100%)}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:54px;left:56px;z-index:60;font-size:36px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:128px;left:56px;z-index:60;font-size:30px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:10px 26px;border-radius:999px;background:rgba(0,40,70,.55)}
#title{position:absolute;top:230px;left:0;right:0;text-align:center;z-index:55;font-family:Cond;text-transform:uppercase;line-height:.98;font-size:112px;color:#eaf9ff;text-shadow:0 0 26px rgba(0,200,255,.8),0 0 70px rgba(0,140,255,.5),0 6px 30px #000}
#title .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.95),0 0 70px rgba(255,42,60,.55),0 6px 30px #000}
#title .cyan{color:#3df2ff}
#caption{position:absolute;top:1245px;left:0;right:0;text-align:center;z-index:55;padding:0 44px}
#caption span{display:inline-block;background:rgba(2,12,26,.85);border:2px solid rgba(0,229,255,.45);color:#eaf9ff;font-size:47px;line-height:1.28;padding:20px 38px;border-radius:26px;max-width:940px;box-shadow:0 0 26px rgba(0,180,255,.3)}
#caption b{color:#ffe93c;text-shadow:0 0 12px rgba(255,220,0,.7)}
#footer{position:absolute;left:0;right:0;top:1620px;text-align:center;font-size:36px;letter-spacing:4px;color:#6fd8f2;z-index:55;text-shadow:0 0 14px rgba(0,200,255,.6)}
</style></head><body>
<canvas id="gl" width="1080" height="1920"></canvas><div id="vignette"></div>
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div>
<div id="topic">SQL INJECTION • DEMO</div><div id="title"></div>
<div id="caption"><span></span></div><div id="footer">CYBER SECURITY • HINDI MEIN</div>
<script type="importmap">{"imports":{"three":"../../../video-tools/node_modules/three/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const STARTS=__STARTS__, DURS=__DURS__, TOTAL=__TOTAL__, CAPS=__CAPS__, TITLES=__TITLES__;
const canvas=document.getElementById('gl');
const renderer=new THREE.WebGLRenderer({canvas,antialias:false});
renderer.setSize(540,960,false);canvas.style.width='1080px';canvas.style.height='1920px'; renderer.shadowMap.enabled=false;
renderer.shadowMap.type=THREE.PCFSoftShadowMap;
renderer.toneMapping=THREE.ACESFilmicToneMapping; renderer.toneMappingExposure=1.25;
const scene=new THREE.Scene(); scene.background=new THREE.Color(0x02030a);
scene.fog=new THREE.FogExp2(0x02030a,0.028);
const camera=new THREE.PerspectiveCamera(46,1080/1920,0.1,100);
const M=(c,r=0.6,m=0.3,e=0x000000,ei=0)=>new THREE.MeshStandardMaterial({color:c,roughness:r,metalness:m,emissive:e,emissiveIntensity:ei});
function box(w,h,d,mat,x=0,y=0,z=0){const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;return o;}
function glowSprite(color,scale,opacity=0.55){
  const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');
  const gr=g.createRadialGradient(64,64,2,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');
  gr.addColorStop(0.25,color);gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(0,0,128,128);
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(c),transparent:true,opacity,blending:THREE.AdditiveBlending,depthWrite:false}));
  s.scale.set(scale,scale,1);return s;}
// lights
scene.add(new THREE.AmbientLight(0x223355,0.7));
const blueL=new THREE.PointLight(0x0088ff,60,30); blueL.position.set(-7,5,-3); scene.add(blueL);
const redL=new THREE.PointLight(0xff2233,50,30); redL.position.set(7,4,-2); scene.add(redL);
const faceL=new THREE.PointLight(0x33ddff,26,9); faceL.position.set(0,2.6,-1.6); scene.add(faceL);
const topL=new THREE.SpotLight(0x99ccff,80,30,0.7,0.6); topL.position.set(0,9,2); topL.castShadow=true;topL.shadow.mapSize.set(512,512); scene.add(topL);
// room
const floor=new THREE.Mesh(new THREE.PlaneGeometry(46,46),M(0x05070f,0.3,0.7));
floor.rotation.x=-Math.PI/2; floor.receiveShadow=true; scene.add(floor);
const grid=new THREE.GridHelper(44,44,0x00aacc,0x06334d); grid.position.y=0.02;
grid.material.transparent=true; grid.material.opacity=0.35; scene.add(grid);
const wall=box(30,14,0.4,M(0x070b18,0.9,0.1),0,7,7.5); scene.add(wall);
for(const [x,c] of [[-8.5,0x00ccff],[8.5,0xff2a3c]]){
  const strip=box(0.16,9,0.16,M(0x111111,0.4,0.2,c,2.6),x,4.5,5.5); scene.add(strip);
  const gl=glowSprite(c===0x00ccff?'rgba(0,180,255,.8)':'rgba(255,40,60,.8)',7,0.4); gl.position.set(x,4.5,5.2); scene.add(gl);}
// code texture
function codeTexture(hue){
  const c=document.createElement('canvas');c.width=512;c.height=320;const g=c.getContext('2d');
  g.fillStyle='#02101f';g.fillRect(0,0,512,320);
  const words=['SELECT * FROM users','WHERE id = ','admin','password','UNION SELECT','DROP TABLE','OR 1=1 --','login.php','query.execute()','root@server:~#','access.log','192.168.1.1'];
  g.font='bold 21px monospace';
  for(let i=0;i<13;i++){const y=34+i*23;let x=18+((i*37)%60);
    for(let j=0;j<3;j++){const w=words[(i*3+j)%words.length];
      g.fillStyle=(i+j)%4===0?'#ff5566':(hue?'#3df2ff':'#37f5c8');
      g.shadowColor=g.fillStyle;g.shadowBlur=8;g.fillText(w,x,y);x+=g.measureText(w).width+22;}}
  const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;}
// desk + monitors
const desk=new THREE.Group(); scene.add(desk);
desk.add(box(7.6,0.22,2.4,M(0x111826,0.35,0.6),0,1.45,-0.2));
for(const x of[-3.5,3.5])desk.add(box(0.22,1.45,2.0,M(0x0a0f1a,0.5,0.5),x,0.72,-0.2));
const stripF=box(7.6,0.07,0.07,M(0x111111,0.4,0.2,0x00e5ff,2.4),0,1.32,-1.42);desk.add(stripF);
const screens=[];
[[-2.35,0.42],[0,0],[2.35,-0.42]].forEach(([x,ry],i)=>{
  const mon=new THREE.Group(); mon.position.set(x,2.55,-0.55); mon.rotation.y=ry;
  mon.add(box(2.25,1.4,0.09,M(0x0b1220,0.3,0.7)));
  const scr=new THREE.Mesh(new THREE.PlaneGeometry(2.08,1.24),
    new THREE.MeshBasicMaterial({map:codeTexture(i%2)}));
  scr.position.z=-0.055; scr.rotation.y=Math.PI; mon.add(scr); screens.push(scr);
  mon.add(box(0.14,0.75,0.14,M(0x0b1220,0.4,0.6),0,-1.05,0.1));
  const gl=glowSprite('rgba(0,190,255,.75)',3.4,0.35); gl.position.z=-0.4; mon.add(gl);
  desk.add(mon);});
const kb=box(2.6,0.09,0.85,M(0x0d1524,0.4,0.5,0x003344,0.5),0,1.62,0.55); desk.add(kb);
// hooded figure (stylized)
const fig=new THREE.Group(); fig.position.set(0,0.35,1.55); fig.scale.setScalar(1.22); scene.add(fig);
const cloth=M(0x101a2e,0.85,0.05), cloth2=M(0x0a1220,0.9,0.05);
const torso=new THREE.Mesh(new THREE.CapsuleGeometry(0.78,0.9,8,24),cloth);
torso.position.y=2.0; torso.scale.set(1.15,1,0.8); torso.castShadow=true; fig.add(torso);
const shoulders=new THREE.Mesh(new THREE.SphereGeometry(0.85,28,20),cloth);
shoulders.position.y=2.72; shoulders.scale.set(1.35,0.62,0.85); shoulders.castShadow=true; fig.add(shoulders);
const hood=new THREE.Mesh(new THREE.SphereGeometry(0.62,32,24,0,Math.PI*2,0,Math.PI*0.78),cloth2);
hood.position.set(0,3.42,0.05); hood.rotation.x=0.5; hood.castShadow=true; fig.add(hood);
const face=new THREE.Mesh(new THREE.SphereGeometry(0.44,28,20),M(0x05070c,0.95,0));
face.position.set(0,3.32,-0.14); fig.add(face);
const mask=box(0.62,0.3,0.1,M(0x0d1626,0.8,0.1),0,3.16,-0.5); fig.add(mask);
const rim=new THREE.Mesh(new THREE.TorusGeometry(0.55,0.035,10,40),M(0x220000,0.5,0.2,0xff2a3c,1.6));
rim.position.set(0,3.38,-0.28); rim.rotation.x=0.35; fig.add(rim);
const arms=[];
for(const s of[-1,1]){
  const arm=new THREE.Mesh(new THREE.CapsuleGeometry(0.24,0.95,6,16),cloth);
  arm.position.set(s*0.95,2.15,-0.45); arm.rotation.set(1.05,0,s*0.35); arm.castShadow=true; fig.add(arm); arms.push(arm);
  const hand=new THREE.Mesh(new THREE.SphereGeometry(0.2,16,12),M(0x8a6a55,0.7,0));
  hand.position.set(s*0.62,1.72,-0.95); fig.add(hand);}
const chair=box(1.5,1.9,0.18,M(0x0a0f1c,0.7,0.3),0,2.0,0.95); fig.add(chair);
// database stack right
const db=new THREE.Group(); db.position.set(4.9,0,-2.6); scene.add(db);
const dbMats=[];
for(let i=0;i<3;i++){
  const mat=M(0x0a2438,0.25,0.8,0x00aacc,0.35); dbMats.push(mat);
  const disc=new THREE.Mesh(new THREE.CylinderGeometry(1.05,1.05,0.62,40),mat);
  disc.position.y=0.75+i*0.72; disc.castShadow=true; db.add(disc);
  const ring=new THREE.Mesh(new THREE.TorusGeometry(1.06,0.045,10,48),M(0x111111,0.4,0.2,0x00e5ff,2.2));
  ring.rotation.x=Math.PI/2; ring.position.y=disc.position.y+0.31; db.add(ring);}
const dbGlow=glowSprite('rgba(0,200,255,.8)',5,0.4); dbGlow.position.set(4.9,1.8,-2.6); scene.add(dbGlow);
// login panel floating left
const loginCanvas=document.createElement('canvas'); loginCanvas.width=640; loginCanvas.height=400;
const loginTex=new THREE.CanvasTexture(loginCanvas); loginTex.colorSpace=THREE.SRGBColorSpace;
const login=new THREE.Mesh(new THREE.PlaneGeometry(3.6,2.25),
  new THREE.MeshBasicMaterial({map:loginTex,transparent:true,side:THREE.DoubleSide}));
login.position.set(-3.1,4.3,-4.6); login.rotation.y=Math.PI-0.38; scene.add(login);
const loginFrame=box(3.7,2.35,0.06,M(0x0a1830,0.3,0.6,0x00aacc,0.25),-3.16,4.3,-4.54);
loginFrame.rotation.y=Math.PI-0.38; scene.add(loginFrame);
let lastLogin='';
function drawLogin(typed,granted){
  const key=typed+'|'+granted; if(key===lastLogin)return; lastLogin=key;
  const g=loginCanvas.getContext('2d');
  g.fillStyle='rgba(3,16,32,0.96)'; g.fillRect(0,0,640,400);
  g.strokeStyle=granted?'#ff2a3c':'#00e5ff'; g.lineWidth=5; g.strokeRect(4,4,632,392);
  g.fillStyle='#aef3ff'; g.font='bold 40px sans-serif'; g.fillText('🔐 LOGIN',36,62);
  g.font='26px sans-serif'; g.fillStyle='#7df3ff'; g.fillText('Username',36,122);
  g.strokeStyle='rgba(0,229,255,.7)'; g.lineWidth=3; g.strokeRect(36,140,568,62);
  g.font='bold 36px monospace'; g.fillStyle='#ffe93c'; g.fillText(typed,52,183);
  g.font='26px sans-serif'; g.fillStyle='#7df3ff'; g.fillText('Password',36,248);
  g.strokeRect(36,266,568,62); g.fillStyle='#dff6ff'; g.font='36px monospace'; g.fillText('••••••••',52,309);
  g.fillStyle=granted?'#ff2a3c':'#0077aa'; g.fillRect(36,342,568,46);
  g.fillStyle='#fff'; g.font='bold 30px sans-serif'; g.textAlign='center';
  g.fillText(granted?'⚠ ACCESS GRANTED':'LOGIN',320,375); g.textAlign='left';
  loginTex.needsUpdate=true;}
drawLogin('admin',false);
// data stream monitor -> database
const curve=new THREE.CatmullRomCurve3([new THREE.Vector3(0.8,2.9,-0.8),
  new THREE.Vector3(2.4,3.8,-2.2),new THREE.Vector3(4.0,3.2,-2.6),new THREE.Vector3(4.9,2.2,-2.6)]);
const tube=new THREE.Mesh(new THREE.TubeGeometry(curve,48,0.035,8),
  new THREE.MeshBasicMaterial({color:0xff2a3c,transparent:true,opacity:0}));
scene.add(tube);
const streamN=90, streamPos=new Float32Array(streamN*3);
const streamGeo=new THREE.BufferGeometry();
streamGeo.setAttribute('position',new THREE.BufferAttribute(streamPos,3));
const stream=new THREE.Points(streamGeo,new THREE.PointsMaterial({color:0xff5566,size:0.14,
  transparent:true,opacity:0,blending:THREE.AdditiveBlending,depthWrite:false}));
scene.add(stream);
// data cards flying out
const cards=[];
const cardTexts=['USER: rahul','PASS: ****92','PHONE: 98XXXX','EMAIL: a@b.in','USER: priya','PASS: ****17'];
cardTexts.forEach((txt,i)=>{
  const c=document.createElement('canvas');c.width=320;c.height=110;const g=c.getContext('2d');
  g.fillStyle='rgba(40,4,10,0.95)';g.fillRect(0,0,320,110);
  g.strokeStyle='#ff2a3c';g.lineWidth=4;g.strokeRect(3,3,314,104);
  g.fillStyle='#ffb3ba';g.font='bold 34px monospace';g.fillText(txt,22,68);
  const tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;
  const card=new THREE.Mesh(new THREE.PlaneGeometry(1.7,0.58),
    new THREE.MeshBasicMaterial({map:tex,transparent:true,opacity:0,side:THREE.DoubleSide}));
  scene.add(card); cards.push(card);});
// shield
const shieldShape=new THREE.Shape();
shieldShape.moveTo(0,1.5);shieldShape.lineTo(1.15,1.05);shieldShape.lineTo(1.15,-0.3);
shieldShape.quadraticCurveTo(1.15,-1.25,0,-1.7);shieldShape.quadraticCurveTo(-1.15,-1.25,-1.15,-0.3);
shieldShape.lineTo(-1.15,1.05);shieldShape.closePath();
const shield=new THREE.Mesh(new THREE.ExtrudeGeometry(shieldShape,{depth:0.16,bevelEnabled:true,bevelSize:0.05,bevelThickness:0.05}),
  M(0x0a4a6d,0.2,0.7,0x00ccff,0.45));
shield.position.set(3.4,2.6,-3.4); shield.scale.setScalar(0.001); scene.add(shield);
const shieldGlow=glowSprite('rgba(0,200,255,.85)',6,0); shieldGlow.position.copy(shield.position); scene.add(shieldGlow);
// dust particles
const dustN=260,dustPos=new Float32Array(dustN*3);
for(let i=0;i<dustN;i++){dustPos[i*3]=(Math.sin(i*12.9898)*43758.5453%1)*16;
  dustPos[i*3+1]=((i*37)%80)/10; dustPos[i*3+2]=((i*53)%90)/10-6;}
const dustGeo=new THREE.BufferGeometry();dustGeo.setAttribute('position',new THREE.BufferAttribute(dustPos,3));
scene.add(new THREE.Points(dustGeo,new THREE.PointsMaterial({color:0x66d9ff,size:0.05,transparent:true,opacity:0.55,blending:THREE.AdditiveBlending,depthWrite:false})));
// camera poses per segment [pos, look]
const POSES=[
 [[-7.5,4.2,-14.5],[0,2.7,0]], [[7.0,3.8,-12.5],[0,2.8,0]],
 [[-6.5,4.4,-13.0],[-1.4,3.1,-1.2]], [[4.5,4.0,-14.0],[2.2,2.5,-2.0]],
 [[8.5,4.8,-13.0],[4.4,2.3,-2.6]], [[0,4.0,-16.5],[0,2.8,0]],
 [[7.8,4.4,-13.5],[3.8,2.6,-3.0]], [[-5.5,5.2,-17.5],[0,2.9,0]],
 [[-5.5,5.2,-17.5],[0,2.9,0]]];
const smooth=x=>x*x*(3-2*x), clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const titleEl=document.getElementById('title'),capEl=document.querySelector('#caption span'),
      prog=document.getElementById('progress');
let curSeg=-1;
window.renderAt=function(t){
  let seg=0; for(let i=0;i<STARTS.length;i++) if(t>=STARTS[i]) seg=i;
  const local=t-STARTS[seg], segDur=(seg<7?STARTS[seg+1]:TOTAL)-STARTS[seg];
  const p=clamp(local/segDur);
  if(seg!==curSeg){curSeg=seg;titleEl.innerHTML=TITLES[seg];capEl.innerHTML=CAPS[seg];}
  const slam=clamp(local/0.45), es=1-Math.pow(1-slam,3);
  titleEl.style.opacity=es; titleEl.style.transform=`scale(${1.35-0.35*es}) translateY(${(1-es)*-40}px)`;
  const capIn=clamp((local-0.1)/0.4), capOut=clamp((DURS[seg]-local)/0.25);
  document.getElementById('caption').style.opacity=Math.min(capIn,capOut);
  document.getElementById('caption').style.transform=`translateY(${(1-capIn)*50}px)`;
  prog.style.transform=`scaleX(${t/TOTAL})`;
  // camera: ease from pose[seg] to pose[seg+1] in latter 70%
  const cp=smooth(clamp((p-0.25)/0.75));
  const A=POSES[seg],B=POSES[Math.min(seg+1,8)];
  const pos=A[0].map((v,i)=>v+(B[0][i]-v)*cp), look=A[1].map((v,i)=>v+(B[1][i]-v)*cp);
  pos[1]+=Math.sin(t*0.7)*0.12; pos[0]+=Math.sin(t*0.45)*0.18;
  camera.position.set(...pos); camera.lookAt(...look);
  // figure typing bob
  fig.position.y=0.35+Math.sin(t*2.1)*0.03; fig.rotation.y=Math.sin(t*0.5)*0.05;
  arms[0].rotation.x=1.05+Math.sin(t*9)*0.05; arms[1].rotation.x=1.05+Math.cos(t*10.5)*0.05;
  faceL.intensity=24+Math.sin(t*13)*3+Math.sin(t*3.7)*4;
  redL.intensity=seg>=3&&seg<=5?75:45; blueL.intensity=seg>=6?80:55;
  // login typing in seg2, granted seg3+
  const full="admin' OR 1=1 --";
  let typed='admin';
  if(seg===2) typed=full.slice(0,Math.floor(clamp(local/(DURS[2]*0.85))*full.length));
  else if(seg>2) typed=full;
  drawLogin(typed,seg>=3&&seg<=5);
  login.position.y=4.3+Math.sin(t*1.3)*0.08; loginFrame.position.y=login.position.y;
  const loginScale=seg===0?0.55:seg===1?0.7+0.3*smooth(p):1;
  login.scale.setScalar(loginScale); loginFrame.scale.setScalar(loginScale);
  // stream seg3-5
  const streamOn=(seg>=3&&seg<=5)?clamp(local/0.6)*(seg===5?1-p*0.7:1):0;
  tube.material.opacity=streamOn*0.85; stream.material.opacity=streamOn;
  for(let i=0;i<streamN;i++){
    const u=((t*0.35)+(i/streamN))%1, pt=curve.getPoint(u);
    streamPos[i*3]=pt.x+Math.sin(i*7+t*6)*0.06;streamPos[i*3+1]=pt.y+Math.cos(i*5+t*5)*0.06;streamPos[i*3+2]=pt.z;}
  streamGeo.attributes.position.needsUpdate=true;
  // database alarm seg3-5, calm blue seg6+
  const alarm=(seg>=3&&seg<=5)?(0.6+0.4*Math.sin(t*7)):0;
  dbMats.forEach(m=>{m.emissive.setHex(alarm>0?0xff2233:0x00aacc);m.emissiveIntensity=0.3+alarm*0.55;});
  db.rotation.y=t*0.25; dbGlow.material.opacity=0.35+alarm*0.4;
  // cards fly seg4-5
  cards.forEach((card,i)=>{
    const on=(seg===4||seg===5);
    const u=on?((local*0.55)+(i/cards.length))%1:0;
    card.material.opacity=on?Math.sin(u*Math.PI):0;
    card.position.set(4.9-u*3.4+Math.sin(i*2.4)*1.1,2.4+u*2.6+Math.cos(i*1.7)*0.5,-2.6+u*3.2);
    card.rotation.set(Math.sin(t+i)*0.25,Math.PI+Math.cos(t*0.8+i)*0.45,Math.sin(i+t*0.6)*0.2);});
  // shield seg6+
  const sh=seg>=6?smooth(clamp(local/0.8)):0;
  shield.scale.setScalar(Math.max(0.001,sh*(1+Math.sin(t*2.4)*0.03)));
  shield.rotation.y=Math.sin(t*0.9)*0.22; shieldGlow.material.opacity=sh*0.55;
  renderer.render(scene,camera);
};
window.__ready=true; window.renderAt(0);
</script></body></html>
"""
if __name__=='__main__':
    starts,durs,total=make_voice(); build_html(starts,durs,total); mix_audio(starts,total)
