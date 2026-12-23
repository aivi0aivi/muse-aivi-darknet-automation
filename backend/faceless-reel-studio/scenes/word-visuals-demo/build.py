# -*- coding: utf-8 -*-
"""Word-to-visual demo: script first, every sentence visual matches its key words."""
import os, subprocess, json, concurrent.futures
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'
S = [
 ("एक पासवर्ड सब जगह इस्तेमाल करते हो? ये सबसे बड़ी गलती है!",
  "Ek <b>password</b> sab jagah? Sabse badi <b>galti!</b>", "EK PASSWORD<br><span class='red'>SAB JAGAH?</span>"),
 ("कोई छोटी वेबसाइट हैक हुई, तो तुम्हारा पासवर्ड लीक हो गया।",
  "Chhoti website hack, <b>password leak!</b>", "WEBSITE HACK<br><span class='red'>PASSWORD LEAK!</span>"),
 ("हैकर वही पासवर्ड पहले जीमेल पर ट्राई करेगा।",
  "Hacker wahi password <b>Gmail</b> par try karega", "GMAIL PAR<br><span class='red'>TRY HOGA</span>"),
 ("वही पासवर्ड इंस्टाग्राम पर भी चल जाएगा।",
  "Wahi password <b>Instagram</b> par bhi chalega", "INSTAGRAM BHI<br><span class='red'>KHUL GAYA</span>"),
 ("फिर बैंक ऐप तक पहुँचने की कोशिश होगी।",
  "Phir <b>bank app</b> tak koshish hogi", "BANK APP<br><span class='red'>KHATRE MEIN</span>"),
 ("फोन पर ओटीपी आया, तो समझो खतरा घर तक आ गया।",
  "Phone par <b>OTP</b> aaya? Khatra aa gaya!", "OTP AAYA?<br><span class='red'>KHATRA AA GAYA</span>"),
 ("बचाव सिंपल है, हर अकाउंट का अलग पासवर्ड, और टू स्टेप वेरिफिकेशन ऑन रखो।",
  "Bachav: <b>alag password + 2-step ON</b>", "BACHAV<br><span class='cyan'>SIMPLE HAI</span>"),
 ("आज ही पासवर्ड बदलो, और ए आई वी आई डार्कनेट को सब्सक्राइब करो।",
  "Aaj hi password badlo, <b>AIVI DARKNET</b> subscribe karo", "<span class='cyan'>AIVI DARKNET</span>"),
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
    for d in durs: starts.append(round(t,3)); t+=d+0.6
    total=round(t+1.2,3)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    print('total',total); return starts,durs,total

def mix_audio(starts,total):
    inputs,filters=[],[]; n=len(starts)
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.10,atrim=0:{total:.2f}[mus]')
    whoosh=[starts[1],starts[2],starts[5],starts[6]]
    for j,wt in enumerate(whoosh):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.3,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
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
html,body{width:1080px;height:1920px;overflow:hidden;background:#02030a;font-family:SansB,sans-serif;color:#eaf9ff}
#bg{position:absolute;inset:0;background:
 radial-gradient(ellipse 900px 700px at 15% 30%,rgba(0,90,255,.35),transparent 60%),
 radial-gradient(ellipse 900px 700px at 88% 62%,rgba(255,30,60,.30),transparent 60%),
 linear-gradient(180deg,#03061a,#010208 60%,#05010d)}
#grid{position:absolute;inset:0;background:
 repeating-linear-gradient(0deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px),
 repeating-linear-gradient(90deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px)}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:50px;left:56px;z-index:60;font-size:36px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:122px;left:56px;z-index:60;font-size:30px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:10px 26px;border-radius:999px;background:rgba(0,40,70,.55)}
#title{position:absolute;top:215px;left:0;right:0;text-align:center;z-index:55;font-family:Cond;text-transform:uppercase;line-height:.98;font-size:118px;text-shadow:0 0 26px rgba(0,200,255,.8),0 6px 30px #000}
#title .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.95),0 6px 30px #000}
#title .cyan{color:#3df2ff}
.scene{position:absolute;left:0;right:0;top:520px;height:760px;z-index:40;display:none}
#caption{position:absolute;top:1330px;left:0;right:0;text-align:center;z-index:55;padding:0 44px}
#caption span{display:inline-block;background:rgba(2,12,26,.88);border:2px solid rgba(0,229,255,.45);font-size:48px;line-height:1.28;padding:20px 38px;border-radius:26px;max-width:950px;box-shadow:0 0 26px rgba(0,180,255,.3)}
#caption b{color:#ffe93c}
#footer{position:absolute;left:0;right:0;top:1620px;text-align:center;font-size:36px;letter-spacing:4px;color:#6fd8f2;z-index:55}
.card{background:rgba(3,18,38,.92);border:3px solid rgba(0,229,255,.55);border-radius:34px;box-shadow:0 0 44px rgba(0,180,255,.35),inset 0 0 60px rgba(0,80,160,.25)}
.red-card{border-color:rgba(255,60,80,.7);box-shadow:0 0 44px rgba(255,40,60,.4)}
.key{font-size:230px;text-align:center;text-shadow:0 0 50px rgba(255,220,0,.8)}
.app-row{display:flex;justify-content:center;gap:36px;margin-top:26px}
.app{width:280px;padding:34px 0 28px;text-align:center;font-size:44px}
.app .ic{font-size:96px;display:block;margin-bottom:12px}
.browser{width:920px;margin:40px auto 0;padding:0 0 44px;overflow:hidden}
.bbar{background:rgba(0,60,110,.7);padding:22px 30px;font-size:36px;color:#aef3ff}
.bbar i{display:inline-block;width:24px;height:24px;border-radius:50%;margin-right:14px}
.stamp{display:inline-block;border:6px solid #ff2a3c;color:#ff4657;font-family:Cond;font-size:74px;padding:8px 34px;transform:rotate(-7deg);border-radius:14px;text-shadow:0 0 22px rgba(255,42,60,.8);margin:44px 0 10px 90px}
.dots{font-size:64px;letter-spacing:14px;color:#ffe93c;text-align:center;margin-top:26px;text-shadow:0 0 20px rgba(255,220,0,.7)}
.term{width:940px;margin:30px auto 0;padding:40px 46px;font-family:monospace;font-size:43px;line-height:1.65;color:#37f5c8;text-align:left;min-height:560px}
.term .r{color:#ff5566}.term .y{color:#ffe93c}.term .c{color:#3df2ff}
.phone{width:470px;height:740px;margin:0 auto;border-radius:64px;border:6px solid rgba(0,229,255,.7);background:linear-gradient(160deg,#0a1430,#160a2e);box-shadow:0 0 60px rgba(0,180,255,.45);padding:44px 40px;text-align:center;position:relative}
.phone .notch{width:170px;height:26px;border-radius:14px;background:#000;margin:0 auto 40px}
.field{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.35);border-radius:20px;padding:26px;font-size:42px;margin:26px 0;text-align:left}
.btn{background:linear-gradient(90deg,#ff2a3c,#ff7a3c);border-radius:20px;padding:28px;font-size:46px;box-shadow:0 0 34px rgba(255,60,60,.6)}
.notif{background:rgba(20,26,48,.96);border:3px solid #ffe93c;border-radius:30px;padding:36px;font-size:44px;text-align:left;box-shadow:0 0 44px rgba(255,220,0,.45)}
.notif .otp{font-size:92px;color:#ffe93c;letter-spacing:10px;display:block;margin-top:14px}
.shield{font-size:300px;text-align:center;text-shadow:0 0 60px rgba(0,200,255,.85)}
.check{width:900px;margin:10px auto 0;padding:36px 48px;font-size:50px;line-height:1.9}
.check .tick{color:#37f5c8}
.sub-btn{width:640px;margin:60px auto 0;text-align:center;font-family:Cond;font-size:84px;padding:34px 0;border-radius:28px;background:linear-gradient(90deg,#ff2a3c,#c4002e);box-shadow:0 0 54px rgba(255,42,60,.7)}
.big-ic{font-size:280px;text-align:center}
.vault{width:760px;margin:20px auto 0;padding:50px 0 44px;text-align:center}
.ring{width:300px;height:300px;border-radius:50%;border:16px solid rgba(0,229,255,.75);margin:0 auto;box-shadow:0 0 44px rgba(0,200,255,.5),inset 0 0 44px rgba(0,200,255,.35);display:flex;align-items:center;justify-content:center;font-size:120px}
</style></head><body>
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">PASSWORD LEAK • DEMO</div>
<div id="title"></div>

<div class="scene" id="sc0">
  <div class="key r" data-d="0">🔑</div>
  <div class="app-row">
    <div class="app card r" data-d=".18"><span class="ic">✉️</span>Gmail</div>
    <div class="app card r" data-d=".34"><span class="ic">📸</span>Instagram</div>
    <div class="app card r" data-d=".5"><span class="ic">🏦</span>Bank</div>
  </div>
  <div class="dots r" data-d=".66">••••••••</div>
</div>

<div class="scene" id="sc1">
  <div class="browser card red-card r" data-d="0">
    <div class="bbar"><i style="background:#ff4657"></i><i style="background:#ffe93c"></i><i style="background:#37f5c8"></i>chhoti-website.com</div>
    <div class="stamp r" data-d=".25">DATABASE LEAKED</div>
    <div class="dots r" data-d=".45">password: ••••••••</div>
    <div class="dots r" data-d=".62" style="color:#ff5566">⚠ 10,000 passwords bahar!</div>
  </div>
</div>

<div class="scene" id="sc2">
  <div class="term card r" data-d="0">
    <div class="c">$ hacker@dark:~#</div>
    <div class="type" data-d=".12" data-text="> login gmail.com"></div>
    <div class="type y" data-d=".38" data-text="> trying leaked password..."></div>
    <div class="type" data-d=".62" data-text="> password: ••••••••"></div>
    <div class="type r" data-d=".82" data-text="> ACCESS GRANTED ✔"></div>
  </div>
</div>

<div class="scene" id="sc3">
  <div class="phone r" data-d="0">
    <div class="notch"></div>
    <div style="font-size:110px">📸</div>
    <div style="font-size:52px;margin-top:8px">Instagram</div>
    <div class="field r" data-d=".2">username: tumhara_id</div>
    <div class="field r" data-d=".42">password: ••••••••</div>
    <div class="btn r" data-d=".62">Login ho gaya ⚠</div>
  </div>
</div>

<div class="scene" id="sc4">
  <div class="vault card red-card r" data-d="0">
    <div class="ring r" data-d=".15">🏦</div>
    <div style="font-size:56px;margin-top:36px">Bank App</div>
    <div class="dots r" data-d=".4">•••• ••••</div>
    <div class="r" data-d=".62" style="font-size:48px;color:#ff5566;margin-top:20px">🚨 Login koshish chal rahi hai</div>
  </div>
</div>

<div class="scene" id="sc5">
  <div class="phone r" data-d="0" style="border-color:rgba(255,220,0,.8)">
    <div class="notch"></div>
    <div class="notif r" data-d=".18">📩 Bank SMS<span class="otp">OTP: 482913</span>kisi ko mat batao!</div>
    <div class="r" data-d=".55" style="font-size:150px;margin-top:44px">🚨</div>
    <div class="r" data-d=".7" style="font-size:48px;color:#ff5566">Koi tumhare account mein ghus raha hai</div>
  </div>
</div>

<div class="scene" id="sc6">
  <div class="shield r" data-d="0">🛡️</div>
  <div class="check card r" data-d=".2">
    <div><span class="tick">✔</span> Har account: alag password</div>
    <div><span class="tick">✔</span> 2-Step Verification: <b style="color:#ffe93c">ON</b></div>
  </div>
</div>

<div class="scene" id="sc7">
  <div class="big-ic r" data-d="0">🔐</div>
  <div class="sub-btn r" data-d=".3">SUBSCRIBE ▶</div>
  <div class="r" data-d=".55" style="text-align:center;font-size:48px;margin-top:44px;color:#7df3ff">Cyber Security • Hindi Mein</div>
</div>

<div id="caption"><span></span></div>
<div id="footer">CYBER SECURITY • HINDI MEIN</div>
<script>
const STARTS=__STARTS__, DURS=__DURS__, TOTAL=__TOTAL__, CAPS=__CAPS__, TITLES=__TITLES__;
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
window.renderAt=function(t){
  document.getElementById('progress').style.transform='scaleX('+(t/TOTAL)+')';
  let idx=0; for(let i=0;i<STARTS.length;i++) if(t>=STARTS[i]) idx=i;
  const p=clamp((t-STARTS[idx])/Math.max(DURS[idx],0.1));
  document.getElementById('title').innerHTML=TITLES[idx];
  const tp=ease(p*4);
  document.getElementById('title').style.transform='scale('+(0.85+0.15*tp)+')';
  document.getElementById('title').style.opacity=tp;
  document.querySelector('#caption span').innerHTML=CAPS[idx];
  for(let i=0;i<8;i++){
    const sc=document.getElementById('sc'+i);
    sc.style.display=(i===idx)?'block':'none';
    if(i!==idx) continue;
    const zoom=1+0.05*p;
    sc.style.transform='scale('+zoom+')';
    sc.querySelectorAll('.r').forEach(el=>{
      const d=parseFloat(el.dataset.d||0), q=ease((p-d)/0.22);
      el.style.opacity=q;
      el.style.transform='translateY('+((1-q)*70)+'px) scale('+(0.88+0.12*q)+')';
    });
    sc.querySelectorAll('.type').forEach(el=>{
      const d=parseFloat(el.dataset.d||0), full=el.dataset.text;
      const n=Math.floor(clamp((p-d)/0.2)*full.length);
      el.textContent=full.slice(0,n)+(n<full.length&&n>0?'▌':'');
    });
  }
};
window.__ready=true;
</script></body></html>"""

if __name__=='__main__':
    starts,durs,total=make_voice()
    html=TEMPLATE.replace('__STARTS__',json.dumps(starts)).replace('__DURS__',json.dumps(durs))\
        .replace('__TOTAL__',str(total))\
        .replace('__CAPS__',json.dumps([s[1] for s in S]))\
        .replace('__TITLES__',json.dumps([s[2] for s in S]))
    open('index.html','w').write(html); print('html built')
    mix_audio(starts,total)
