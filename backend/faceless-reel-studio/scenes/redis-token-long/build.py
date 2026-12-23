# -*- coding: utf-8 -*-
"""Redis GitHub Token Hijack LONG (58 scene, 1920x1080) — Boss order 22 Dec 2026.
Style 2 Dark Neon, animation at the Redis Short demo level. Never a footer."""
import os, re, subprocess, json, concurrent.futures, random, html as H
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
VOICE='avocado_v2:vdc_31875_hi_in_0c994afa'
SCRIPT=os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Long-Script-Redis-GitHub-Token-Hijack-2026-12-22.md')

def parse_script():
    txt=open(SCRIPT,encoding='utf-8').read()
    scenes=[]
    for m in re.finditer(r'### Scene (\d+)\nSentence: (.+)\nSubtitle: (.+)\nKey Words: (.+)',txt):
        n,sent,sub,kw=int(m.group(1)),m.group(2).strip(),m.group(3).strip(),m.group(4).strip()
        sub_html=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',H.escape(sub).replace('**','**'))
        # escape did not touch **; the sub above was escaped first, so directly:
        sub_html=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',sub)
        scenes.append(dict(n=n,sent=sent,sub=sub_html,kw=kw.split(',')[0].strip()))
    assert len(scenes)==58, len(scenes)
    return scenes
S=parse_script()

# title, icon, badge, visual type — every scene relates to a script key word
META=[
 ("TOKEN CHORI!","🎫","⚠️ TOKEN STOLEN","terminal"),("UPDATE PAR SAWAL","⬇️","❓ BHAROSA?","cards"),
 ("REDIS ALERT","🗄️","🚨 DEVELOPER DUNIYA","grid"),("SACH SAAF","⚖️","✅ CONFIRM / ❌ NAHI","checklist"),
 ("2 ENGINEER","👤","⚠️ ACCOUNT HIJACK","cards"),("ASLI CHAABI","🗝️","✅ PEHCHAN ASLI","door"),
 ("9 REPO","📁","⚠️ WORKFLOW PUSH","grid"),("15 MIN • 27 COMMIT","⏱️","🔢 COUNTER CHAL RAHA","counter"),
 ("NORMAL NAHI","📈","⚠️ TEZ SPIKE","meter"),("WORKFLOW","⚙️","▶️ AUTOMATED STEPS","pipeline"),
 ("EK FILE, POORI MACHINE","📄","⚙️ ASAR BADA","cards"),("SIGNING KEY VAULT","🔐","⚠️ KEY TAK PAHUNCH","pipeline"),
 ("OFFICIAL MUHAR","🏅","✅ VERIFIED PACKAGE","ring"),("GALAT HAATH","✋","⚠️ NAKLI BHI ASLI LAGE","cards"),
 ("SUPPLY CHAIN","⛓️","⚠️ EK KADA LAAL","chain"),("16 DECEMBER","📅","⚠️ CREDENTIAL EXPOSE","terminal"),
 ("26 DATABASE","🗄️","⚠️ BACKUP ACCESS","grid"),("SENSITIVE BACKUP","🔒","🏷️ SENSITIVE DATA","door"),
 ("SACH KI SEEMA","🚧","⚖️ CONFIRM vs NAHI","checklist"),("SABOOT NAHI MILA","🔍","✅ TAMPERING CONFIRM NAHI","ring"),
 ("DARNA NAHI","🧭","✅ SAVDHAAN RAHO","meter"),("TOKEN ITNI DOOR","🎫","❓ KAISE PAHUNCHA","path"),
 ("ZYADA POWER","⚡","⚠️ POWER FULL","meter"),("FULL ACCESS","🚪","⚠️ MASTER KEY","grid"),
 ("SABSE BADA RISK","⚠️","🚨 DARWAZE KHULE","ring"),("SCOPE KAM","🎯","✅ SEEMIT TOKEN","ring"),
 ("EK REPO HI","📁","🔒 BAAKI BAND","cards"),("BRANCH PROTECTION","🛡️","⛔ SEEDHA PUSH BAND","shield"),
 ("REVIEWER RAKHO","👥","✅ DO TICK ZAROORI","checklist"),("CHECKPOINT","🚧","⛔ KHEL RUK SAKTA THA","pipeline"),
 ("KEY CI SE BAHAR","🔑","🧱 ALAG VAULT","door"),("KMS VAULT","🏦","🔒 KEY BAHAR NAHI","door"),
 ("SECRET ROTATE","🔄","📅 PURANA BAND","ring"),("PERMISSION LOCK","🔒","⛔ DEFAULT LOCK","checklist"),
 ("WRITE POWER BAND","✏️","👁️ SIRF READ","cards"),("TURANT ALERT","🔔","🚨 FILE BADLI","cards"),
 ("KHUD CHALTI FILE","▶️","⚙️ AUTO RUN","pipeline"),("MAZBOOT MFA","📱","🛡️ ALAG TOKEN","shield"),
 ("LEAK SEEMIT","💧","🧱 NUKSAN RUKA","door"),("GHABRAO MAT","😌","✅ SHAANT RAHO","cards"),
 ("OFFICIAL ADVISORY","📜","🚫 AFWAH NAHI","terminal"),("SOURCE CHECK","📦","🏷️ VERSION DEKHO","ring"),
 ("TOKEN LIST","📋","⚠️ AAJ HI DEKHO","terminal"),("DELETE KARO","🗑️","✅ BEKAAR TOKEN GAYA","cards"),
 ("BADLAV DEKHO","🕵️","❓ ANJAAN BADLAV","terminal"),("ROTATE HI ILAAJ","🔁","⚠️ CHHUPANA NAHI","ring"),
 ("SABAK","📚","✅ CHECKLIST SHURU","checklist"),("BACKUP SURAKSHA","🔐","⚖️ PRODUCTION JAISI","cards"),
 ("LIST CHHOTI","📝","✅ SIRF ZAROORI NAAM","list"),("TEAM KO SHARE","📤","👥 SAB TAK PAHUNCHE","path"),
 ("ROZ KI AADAT","📅","🛡️ SHIELD BANEGI","grid"),("1 • 9 • 15","🔢","⚠️ DARAUNI LINE","counter"),
 ("ROKA JA SAKTA THA","🔒","✅ SAHI LOCK","door"),("CHAAR DEEWAREIN","🧱","🏰 VAULT SURAKSHIT","walls"),
 ("AAJ HI CHECK","✅","🎉 DONE","checklist"),("SUBSCRIBE KARO","🔔","💬 COMMENT KARO","cards"),
 ("SCOPE YA FULL ACCESS?","❓","⚖️ SACH BATAO","cards"),("CHAABIYAN SAMBHALO","🔑","👋 BYE","door"),
]
assert len(META)==58

def make_voice():
    os.makedirs('audio',exist_ok=True)
    def one(i):
        out=f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out)>3000: return i,'cached'
        r=subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi','--speed','95','--output',os.path.abspath(out),'--text-stdin'],input=S[i]['sent'].encode(),capture_output=True,timeout=240)
        return i,'ok' if r.returncode==0 else 'FAIL '+r.stderr.decode()[-300:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i,st in ex.map(one,range(len(S))): print('voice',i+1,st,flush=True)
    durs=[]
    for i in range(len(S)):
        r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'audio/s{i+1:02d}.mp3'],capture_output=True,text=True)
        durs.append(float(r.stdout.strip()))
    json.dump(durs,open('audio/durs.json','w')); print('total voice',round(sum(durs),1)); return durs

CSS="""
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#020617;overflow:hidden;font-family:Sans}
#root{position:relative;width:1920px;height:1080px;background:radial-gradient(1200px 700px at 85% 0%,rgba(255,42,60,.20),transparent 60%),radial-gradient(1100px 700px at 8% 100%,rgba(0,140,255,.22),transparent 60%),#020617;color:#fff;overflow:hidden}
.scene{position:absolute;inset:0}
#badge{position:absolute;left:56px;top:34px;z-index:50;font-family:SansB;font-size:34px;letter-spacing:3px;color:#fff;background:rgba(120,0,18,.75);border:3px solid #ff2a3c;border-radius:16px;padding:12px 26px;box-shadow:0 0 34px rgba(255,42,60,.65)}
#topic{position:absolute;right:56px;top:34px;z-index:50;font-family:SansB;font-size:34px;letter-spacing:3px;color:#aee9ff;background:rgba(2,30,54,.8);border:3px solid #3df2ff;border-radius:16px;padding:12px 26px;box-shadow:0 0 34px rgba(0,200,255,.55)}
#progress{position:absolute;left:0;bottom:0;height:10px;width:100%;background:linear-gradient(90deg,#ff2a3c,#3df2ff);transform-origin:left center;z-index:60}
.big{position:absolute;top:116px;left:120px;right:120px;text-align:center;font-family:Cond;font-size:92px;line-height:1.02;color:#fff;text-shadow:0 0 34px rgba(0,200,255,.75),0 4px 0 rgba(0,0,0,.6);z-index:20;white-space:nowrap}
.big .red{color:#ff4657;text-shadow:0 0 34px rgba(255,42,60,.95)}
.caption{position:absolute;top:718px;left:0;right:0;text-align:center;z-index:40}
.caption span{display:inline-block;max-width:1640px;background:rgba(2,6,23,.92);border:3px solid rgba(61,242,255,.55);border-radius:22px;padding:20px 44px;font-family:SansB;font-size:47px;line-height:1.25;color:#fff;box-shadow:0 0 36px rgba(0,180,255,.35)}
.caption b{color:#ffe93c}
.warntag{position:absolute;z-index:25;font-family:SansB;font-size:40px;color:#fff;background:rgba(120,0,18,.88);border:4px solid #ff2a3c;border-radius:18px;padding:14px 30px;box-shadow:0 0 40px rgba(255,42,60,.75);white-space:nowrap}
.warntag.green{background:rgba(0,70,34,.9);border-color:#2ee66b;box-shadow:0 0 40px rgba(46,230,107,.6)}
.term{position:absolute;left:330px;top:232px;width:1180px;height:336px;background:rgba(2,10,24,.94);border:4px solid rgba(61,242,255,.8);border-radius:26px;box-shadow:0 0 60px rgba(0,180,255,.5);overflow:hidden;z-index:15}
.termbar{height:52px;background:rgba(10,30,54,.95);display:flex;align-items:center;gap:14px;padding:0 24px}
.termbar i{width:26px;height:26px;border-radius:50%;display:block}
.codewrap{position:relative;height:284px;overflow:hidden;padding:18px 34px}
.code{font-family:monospace;font-size:29px;line-height:1.5;color:#8ef3ff;white-space:normal}
.code span{display:block;overflow:hidden;white-space:nowrap}
.code .dim{color:#4d7ea8}.code .hi{color:#ffe93c}.code .bad{color:#ff6b7a}
.scan{position:absolute;left:0;right:0;top:0;height:90px;background:linear-gradient(180deg,transparent,rgba(61,242,255,.22),transparent)}
.card{position:absolute;width:400px;height:300px;top:250px;background:rgba(3,20,38,.92);border:4px solid rgba(61,242,255,.85);border-radius:30px;box-shadow:0 0 46px rgba(0,180,255,.5);text-align:center;z-index:15;padding-top:44px}
.card .ic{font-size:130px;line-height:1.1}
.card .lb{font-family:SansB;font-size:42px;color:#eaf9ff;margin-top:20px;padding:0 18px}
.card.red{border-color:#ff2a3c;box-shadow:0 0 46px rgba(255,42,60,.6)}
.conn{position:absolute;left:300px;top:428px;width:1320px;height:8px;background:linear-gradient(90deg,#3df2ff,#ff2a3c);border-radius:6px;box-shadow:0 0 26px rgba(0,200,255,.8);z-index:10}
.packet{position:absolute;top:404px;width:56px;height:56px;border-radius:50%;background:#ffe93c;box-shadow:0 0 44px #ffe93c;z-index:18}
.grid{position:absolute;left:460px;top:240px;width:1000px;display:grid;grid-template-columns:repeat(5,1fr);gap:24px;z-index:15}
.cell{height:100px;border-radius:24px;background:rgba(3,20,38,.92);border:4px solid rgba(61,242,255,.75);box-shadow:0 0 30px rgba(0,180,255,.45);text-align:center;font-size:54px;padding-top:18px}
.cell.red{border-color:#ff2a3c;background:rgba(60,0,12,.92)}
.bigicon{position:absolute;left:760px;width:400px;top:262px;text-align:center;font-size:240px;line-height:1.15;z-index:15;filter:drop-shadow(0 0 55px rgba(255,42,60,.85))}
.ring{position:absolute;left:730px;top:232px;width:460px;height:460px;border:10px dashed rgba(255,42,60,.9);border-radius:50%;box-shadow:0 0 60px rgba(255,42,60,.55),inset 0 0 60px rgba(255,42,60,.3);z-index:10}
.orbit{position:absolute;width:44px;height:44px;border-radius:50%;background:#3df2ff;box-shadow:0 0 34px #3df2ff;z-index:16}
.counter{position:absolute;left:660px;width:600px;top:282px;text-align:center;font-family:Cond;font-size:260px;line-height:1;color:#ffe93c;text-shadow:0 0 50px rgba(255,220,0,.85);z-index:15}
.bars{position:absolute;left:560px;top:600px;width:800px;display:flex;align-items:flex-end;gap:26px;height:80px;z-index:14}
.bar{flex:1;background:linear-gradient(180deg,#3df2ff,#0057ff);border-radius:10px 10px 0 0;box-shadow:0 0 26px rgba(0,180,255,.7);transform-origin:bottom}
.meterwrap{position:absolute;left:460px;top:520px;width:1000px;height:96px;border:6px solid #ff2a3c;border-radius:56px;background:rgba(20,0,4,.88);box-shadow:0 0 44px rgba(255,42,60,.6);overflow:hidden;z-index:15}
.meterfill{height:100%;width:100%;background:linear-gradient(90deg,#ffb300,#ff2a3c);transform-origin:left center}
.pipebox{position:absolute;width:340px;height:260px;top:300px;background:rgba(3,20,38,.92);border:4px solid rgba(61,242,255,.85);border-radius:28px;box-shadow:0 0 42px rgba(0,180,255,.5);text-align:center;z-index:15;padding-top:36px}
.pipebox .ic{font-size:104px;line-height:1.1}.pipebox .lb{font-family:SansB;font-size:40px;color:#eaf9ff;margin-top:16px}
.arrow{position:absolute;top:412px;font-size:58px;color:#3df2ff;text-shadow:0 0 26px rgba(0,200,255,.95);z-index:16}
.checkcard{position:absolute;left:560px;top:238px;width:800px;background:rgba(3,20,38,.94);border:4px solid rgba(61,242,255,.85);border-radius:30px;box-shadow:0 0 50px rgba(0,180,255,.5);z-index:15;padding:28px 48px}
.row{display:flex;align-items:center;gap:26px;font-family:SansB;font-size:40px;color:#eaf9ff;padding:10px 0;border-bottom:2px solid rgba(61,242,255,.25)}
.row:last-child{border-bottom:none}
.tick{width:54px;height:54px;border-radius:50%;background:#0a5c2e;border:4px solid #2ee66b;color:#2ee66b;text-align:center;line-height:48px;font-size:36px;flex:none;box-shadow:0 0 26px rgba(46,230,107,.6)}
.tick.bad{background:#5c0a14;border-color:#ff2a3c;color:#ff6b7a;box-shadow:0 0 26px rgba(255,42,60,.6)}
.door{position:absolute;left:760px;top:238px;width:400px;height:360px;border:8px solid #1d4e79;border-radius:22px;background:linear-gradient(180deg,#0a2c4a,#02070f);box-shadow:0 0 60px rgba(0,180,255,.55);z-index:12;transform-origin:left center}
.knob{position:absolute;right:40px;top:200px;width:46px;height:46px;border-radius:50%;background:#ffe93c;box-shadow:0 0 26px #ffe93c}
.keymove{position:absolute;top:410px;font-size:130px;z-index:18;filter:drop-shadow(0 0 40px rgba(255,220,0,.9))}
.chain{position:absolute;left:330px;top:340px;display:flex;z-index:15}
.link{width:190px;height:190px;border:20px solid #3df2ff;border-radius:50%;margin-left:-44px;box-shadow:0 0 40px rgba(0,200,255,.75),inset 0 0 30px rgba(0,200,255,.35);background:rgba(2,10,24,.55)}
.link.red{border-color:#ff2a3c;box-shadow:0 0 46px rgba(255,42,60,.85)}
.wall{position:absolute;bottom:470px;width:300px;height:320px;background:linear-gradient(180deg,rgba(10,44,74,.95),rgba(2,12,26,.95));border:5px solid #3df2ff;border-radius:20px 20px 0 0;box-shadow:0 0 44px rgba(0,180,255,.55);z-index:13;text-align:center;padding-top:44px}
.wall .ic{font-size:96px}.wall .lb{font-family:SansB;font-size:38px;color:#eaf9ff;margin-top:18px;padding:0 12px}
.particle{position:absolute;border-radius:50%;z-index:2}
"""

def code_lines(n,seed):
    random.seed(100+seed)
    toks=['$ git push origin main','token: ghp_********','auth: engineer-01','workflow: secrets.yml','> checkout repo','reading secrets...','signing key found','commit pushed','[OK] access granted','> deploy step 3/7','hash: 9f2ac41b','runner started','env: PROD_KEYS','[WARN] scope: full','session hijacked','> exfil channel open']
    out=[]
    for i in range(n):
        cls='dim' if i%3==0 else ('bad' if i%7==0 else ('hi' if i%5==0 else ''))
        out.append(f'<span class="{cls}">{random.choice(toks)}  {random.randint(100,999)}</span>')
    return ''.join(out)

def visual(n,meta,kw):
    title,icon,badge,typ=meta; p=f's{n}'
    green=' green' if badge.startswith('✅') else ''
    tag=f'<div class="warntag{green}" id="{p}tag" style="left:50%;top:604px;transform:translateX(-50%)">{badge}</div>'
    # the warntag transform will clash with GSAP; fix left by estimate
    tag=f'<div class="warntag{green}" id="{p}tag" style="left:{960-len(badge)*13}px;top:604px">{badge}</div>'
    if typ=='terminal':
        h=(f'<div class="term" id="{p}term"><div class="termbar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i></div>'
           f'<div class="codewrap"><div class="code" id="{p}code">{code_lines(8,n)}</div><div class="scan" id="{p}scan"></div></div></div>'
           f'<div class="bigicon" id="{p}icon" style="left:1560px;right:auto;top:300px;font-size:170px;width:300px">{icon}</div>')
        js=[(f'#{p}term',"{y:90,opacity:1}","{y:0,opacity:1,duration:.7,ease:'power3.out'}",0.05),
            (f'#{p}code',"{y:0}","{y:-68,duration:DUR,ease:'none'}",0.1),
            (f'#{p}scan',"{y:-90}","{y:380,duration:1.3,yoyo:true,repeat:9,ease:'sine.inOut'}",0.15),
            (f'#{p}icon',"{scale:.6,opacity:1,rotate:-10}","{scale:1,opacity:1,rotate:0,duration:.6,ease:'back.out(1.7)'}",0.2),
            (f'#{p}icon',None,"{y:-22,rotate:6,duration:1.0,yoyo:true,repeat:9,ease:'sine.inOut'}",0.9)]
    elif typ=='cards':
        labels=[kw.upper()[:18],icon,badge.split(' ',1)[-1][:18]]
        cards=''.join(f'<div class="card{" red" if j==1 else ""}" id="{p}c{j}" style="left:{250+j*520}px"><div class="ic">{[icon,"🎫","🔑"][j]}</div><div class="lb">{labels[j]}</div></div>' for j in range(3))
        h=f'<div class="conn" id="{p}conn"></div><div class="packet" id="{p}pkt" style="left:300px"></div>'+cards
        js=[(f'#{p}c{j}',"{y:150,opacity:1,scale:.85}","{y:0,opacity:1,scale:1,duration:.6,ease:'back.out(1.5)'}",0.05+j*0.28) for j in range(3)]
        js+=[(f'#{p}pkt',"{x:0}","{x:1260,duration:2.2,yoyo:true,repeat:5,ease:'sine.inOut'}",0.3),
             (f'#{p}c1',None,"{y:-18,scale:1.05,duration:.9,yoyo:true,repeat:9,ease:'sine.inOut'}",1.2)]
    elif typ=='grid':
        cells=''.join(f'<div class="cell{" red" if j%4==0 else ""}" id="{p}g{j}">{icon}</div>' for j in range(15))
        h=f'<div class="grid" id="{p}grid">{cells}</div>'
        js=[(f'#{p}g{j}',"{scale:.55,opacity:1}","{scale:1,opacity:1,duration:.45,ease:'back.out(1.8)'}",0.05+j*0.14) for j in range(15)]
        js+=[(f'#{p}g{j}',None,"{scale:1.14,duration:.55,yoyo:true,repeat:7,ease:'sine.inOut'}",2.3+j*0.12) for j in range(0,15,3)]
    elif typ=='counter':
        target='27' if n==8 else '15'
        bars=''.join(f'<div class="bar" id="{p}b{j}" style="height:{26+j*9}px"></div>' for j in range(7))
        h=f'<div class="counter" id="{p}cnt">0</div><div class="bars">{bars}</div>'
        js=[(f'#{p}cnt',"{innerText:0}","{innerText:"+target+",duration:2.6,ease:'power2.out',snap:{innerText:1}}",0.1),
            (f'#{p}cnt',None,"{scale:1.09,duration:.6,yoyo:true,repeat:9,ease:'sine.inOut'}",2.8)]
        js+=[(f'#{p}b{j}',"{scaleY:.25}","{scaleY:1,duration:.7,ease:'back.out(1.6)'}",0.2+j*0.22) for j in range(7)]
        js+=[(f'#{p}b{j}',None,"{scaleY:.55,duration:.6,yoyo:true,repeat:9,ease:'sine.inOut'}",2.0+j*0.15) for j in range(7)]
    elif typ=='meter':
        h=(f'<div class="bigicon" id="{p}icon">{icon}</div><div class="meterwrap"><div class="meterfill" id="{p}fill"></div></div>')
        js=[(f'#{p}icon',"{scale:.6,opacity:1}","{scale:1,opacity:1,duration:.6,ease:'back.out(1.7)'}",0.05),
            (f'#{p}fill',"{scaleX:.08}","{scaleX:1,duration:2.4,ease:'power2.inOut'}",0.25),
            (f'#{p}fill',None,"{scaleX:.82,duration:.8,yoyo:true,repeat:9,ease:'sine.inOut'}",2.8),
            (f'#{p}icon',None,"{y:-20,rotate:5,duration:.95,yoyo:true,repeat:9,ease:'sine.inOut'}",0.8)]
    elif typ=='pipeline':
        steps=[("📦","CODE"),("⚙️","BUILD"),("🧪","TEST"),("🔐","SIGN")]
        boxes=''
        for j,(ic,lb) in enumerate(steps):
            boxes+=f'<div class="pipebox" id="{p}p{j}" style="left:{190+j*410}px"><div class="ic">{ic}</div><div class="lb">{lb}</div></div>'
            if j<3: boxes+=f'<div class="arrow" id="{p}a{j}" style="left:{532+j*410}px">➜</div>'
        h=boxes+f'<div class="packet" id="{p}pkt" style="left:330px;top:300px"></div>'
        js=[(f'#{p}p{j}',"{y:130,opacity:1,scale:.85}","{y:0,opacity:1,scale:1,duration:.55,ease:'back.out(1.5)'}",0.05+j*0.4) for j in range(4)]
        js+=[(f'#{p}pkt',"{x:0}","{x:1230,duration:2.6,yoyo:true,repeat:5,ease:'sine.inOut'}",0.3),
             (f'#{p}p3',None,"{scale:1.07,duration:.7,yoyo:true,repeat:9,ease:'sine.inOut'}",2.0)]
        js+=[(f'#{p}a{j}',None,"{x:8,duration:.55,yoyo:true,repeat:11,ease:'sine.inOut'}",0.6+j*0.3) for j in range(3)]
    elif typ=='checklist' or typ=='list':
        rows=[kw.upper()[:22],"SCOPE CHECK","REVIEWER","ALERT ON"]
        h='<div class="checkcard" id="'+p+'card">'+''.join(
            f'<div class="row" id="{p}r{j}"><div class="tick{" bad" if j==3 and n in (4,19) else ""}" id="{p}t{j}">{"✗" if j==3 and n in (4,19) else "✓"}</div>{r}</div>' for j,r in enumerate(rows))+'</div>'
        js=[(f'#{p}card',"{y:110,opacity:1}","{y:0,opacity:1,duration:.65,ease:'power3.out'}",0.05)]
        js+=[(f'#{p}t{j}',"{scale:.3,opacity:1,rotate:-30}","{scale:1,opacity:1,rotate:0,duration:.5,ease:'back.out(2)'}",0.5+j*0.55) for j in range(4)]
        js+=[(f'#{p}r{j}',None,"{x:16,duration:.8,yoyo:true,repeat:7,ease:'sine.inOut'}",2.8+j*0.2) for j in range(4)]
    elif typ=='shield':
        rows=["PASSWORD","PHONE APPROVAL","ALAG TOKEN"]
        h=(f'<div class="bigicon" id="{p}icon" style="left:200px;right:auto;width:460px;top:272px;font-size:270px">🛡️</div>'
           '<div class="checkcard" id="'+p+'card" style="left:900px;width:760px;top:270px">'+''.join(
            f'<div class="row" id="{p}r{j}"><div class="tick" id="{p}t{j}">✓</div>{r}</div>' for j,r in enumerate(rows))+'</div>')
        js=[(f'#{p}icon',"{scale:.6,opacity:1,rotate:8}","{scale:1,opacity:1,rotate:0,duration:.65,ease:'back.out(1.6)'}",0.05),
            (f'#{p}icon',None,"{y:-24,scale:1.06,duration:1.0,yoyo:true,repeat:9,ease:'sine.inOut'}",0.8),
            (f'#{p}card',"{x:160,opacity:1}","{x:0,opacity:1,duration:.65,ease:'power3.out'}",0.25)]
        js+=[(f'#{p}t{j}',"{scale:.3,opacity:1}","{scale:1,opacity:1,duration:.5,ease:'back.out(2)'}",0.7+j*0.55) for j in range(3)]
    elif typ=='door':
        h=(f'<div class="door" id="{p}door"><div class="knob"></div></div>'
           f'<div class="bigicon" id="{p}icon" style="left:835px;width:250px;top:320px;font-size:170px">{icon}</div>'
           f'<div class="keymove" id="{p}key" style="left:360px">🗝️</div>'
           f'<div class="ring" id="{p}ring" style="left:760px;top:238px;width:400px;height:360px"></div>')
        js=[(f'#{p}door',"{rotateY:0,opacity:1}","{rotateY:-38,duration:1.6,ease:'power2.inOut'}",0.4),
            (f'#{p}door',None,"{rotateY:-14,duration:1.2,yoyo:true,repeat:7,ease:'sine.inOut'}",2.2),
            (f'#{p}key',"{x:0,rotate:-14}","{x:282,rotate:16,duration:1.8,ease:'power2.inOut'}",0.2),
            (f'#{p}key',None,"{y:-26,rotate:-8,duration:.9,yoyo:true,repeat:9,ease:'sine.inOut'}",2.2),
            (f'#{p}icon',"{scale:.7,opacity:1}","{scale:1,opacity:1,duration:.6,ease:'back.out(1.6)'}",0.15),
            (f'#{p}ring',"{scale:.85,opacity:.55}","{scale:1.08,opacity:1,duration:1.1,yoyo:true,repeat:9,ease:'sine.inOut'}",0.3)]
    elif typ=='chain':
        h='<div class="chain">'+''.join(f'<div class="link{" red" if j==3 else ""}" id="{p}l{j}"></div>' for j in range(7))+'</div>'
        js=[(f'#{p}l{j}',"{scale:.5,opacity:1,y:60}","{scale:1,opacity:1,y:0,duration:.5,ease:'back.out(1.7)'}",0.05+j*0.24) for j in range(7)]
        js+=[(f'#{p}l{j}',None,"{y:-24,rotate:7,duration:.8,yoyo:true,repeat:9,ease:'sine.inOut'}",2.0+j*0.14) for j in range(7)]
    elif typ=='path':
        h=(f'<div class="conn" id="{p}conn" style="top:470px"></div><div class="packet" id="{p}pkt" style="left:300px;top:446px"></div>'
           f'<div class="card" id="{p}c0" style="left:230px"><div class="ic">{icon}</div><div class="lb">{kw.upper()[:18]}</div></div>'
           f'<div class="card red" id="{p}c1" style="left:1290px"><div class="ic">🔐</div><div class="lb">VAULT</div></div>')
        js=[(f'#{p}c0',"{y:130,opacity:1}","{y:0,opacity:1,duration:.6,ease:'back.out(1.5)'}",0.05),
            (f'#{p}c1',"{y:130,opacity:1}","{y:0,opacity:1,duration:.6,ease:'back.out(1.5)'}",0.7),
            (f'#{p}pkt',"{x:0}","{x:1260,duration:2.4,yoyo:true,repeat:5,ease:'sine.inOut'}",0.3),
            (f'#{p}c1',None,"{scale:1.06,duration:.75,yoyo:true,repeat:9,ease:'sine.inOut'}",1.6)]
    elif typ=='walls':
        walls=[("🎯","KAM SCOPE"),("👥","REVIEWER"),("🔑","ALAG KEY"),("🔔","ALERT")]
        h=''.join(f'<div class="wall" id="{p}w{j}" style="left:{250+j*380}px"><div class="ic">{ic}</div><div class="lb">{lb}</div></div>' for j,(ic,lb) in enumerate(walls))
        js=[(f'#{p}w{j}',"{y:330,opacity:1}","{y:0,opacity:1,duration:.7,ease:'power3.out'}",0.05+j*0.45) for j in range(4)]
        js+=[(f'#{p}w{j}',None,"{scale:1.04,duration:.8,yoyo:true,repeat:7,ease:'sine.inOut'}",2.4+j*0.2) for j in range(4)]
    else: # ring
        h=(f'<div class="ring" id="{p}ring"></div><div class="bigicon" id="{p}icon">{icon}</div>'
           f'<div class="orbit" id="{p}o0" style="left:720px;top:250px"></div><div class="orbit" id="{p}o1" style="left:1150px;top:620px;background:#ff4657;box-shadow:0 0 34px #ff2a3c"></div>')
        js=[(f'#{p}icon',"{scale:.55,opacity:1,rotate:-12}","{scale:1,opacity:1,rotate:0,duration:.65,ease:'back.out(1.7)'}",0.05),
            (f'#{p}icon',None,"{y:-26,rotate:6,duration:1.0,yoyo:true,repeat:9,ease:'sine.inOut'}",0.85),
            (f'#{p}ring',"{scale:.8,opacity:.6,rotate:0}","{scale:1.1,opacity:1,rotate:40,duration:2.2,yoyo:true,repeat:5,ease:'sine.inOut'}",0.15),
            (f'#{p}o0',"{x:0,y:0}","{x:430,y:370,duration:2.4,yoyo:true,repeat:5,ease:'sine.inOut'}",0.2),
            (f'#{p}o1',"{x:0,y:0}","{x:-430,y:-370,duration:2.4,yoyo:true,repeat:5,ease:'sine.inOut'}",0.2)]
    return h+tag,js

def build_html(durs):
    starts=[];t=0.0
    for d in durs: starts.append(t);t+=d+0.35
    total=t+0.7
    particles=''.join(f'<div class="particle" id="pt{i}" style="left:{(i*173)%1860+20}px;top:{(i*311)%980+40}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.5"></div>' for i in range(26))
    sections=[];js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i in range(26):
        js.append(f'tl.to("#pt{i}",{{y:-{90+(i%5)*45},x:{30+(i%4)*20},opacity:.15,duration:{6+(i%4)*2},yoyo:true,repeat:14,ease:"sine.inOut"}},0);')
    kinds=[]
    for i,sc in enumerate(S):
        n=sc['n'];meta=META[i];st=starts[i];en=st+durs[i]+0.35
        if i==len(S)-1: en=total
        title=meta[0]
        vis,vjs=visual(n,meta,sc['kw'])
        kinds.append(f"{meta[3]}-{n}")
        sections.append(f'<section class="scene clip" id="sc{n}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0">'
                        f'<div class="visual" style="position:absolute;inset:0"><div class="big" id="big{n}">{title}</div>{vis}</div>'
                        f'<div class="caption" id="cap{i}"><span>{sc["sub"]}</span></div></section>')
        js.append(f'tl.fromTo("#big{n}",{{scale:1.45,opacity:1}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.02:.2f});')
        js.append(f'tl.fromTo("#cap{i}",{{y:46,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"back.out(1.8)"}},{st+0.08:.2f});')
        js.append(f'tl.to("#cap{i}",{{opacity:0,duration:.22}},{st+durs[i]-0.02:.2f});')
        js.append(f'tl.fromTo("#s{n}tag",{{scale:1.9,opacity:0,rotate:-5}},{{scale:1,opacity:1,rotate:-2,duration:.35,ease:"power4.in"}},{st+min(1.15,durs[i]*0.45):.2f});')
        js.append(f'tl.to("#s{n}tag",{{scale:1.07,duration:.45,yoyo:true,repeat:9,ease:"sine.inOut"}},{st+min(1.6,durs[i]*0.6):.2f});')
        for sel,frm,to,off in vjs:
            to=to.replace('DUR',f'{max(durs[i]-0.2,1.2):.2f}')
            if frm: js.append(f'tl.fromTo("{sel}",{frm},{to},{st+off:.2f});')
            else: js.append(f'tl.to("{sel}",{to},{st+off:.2f});')
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="en" data-resolution="landscape"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1920" data-height="1080">
{particles}<div id="progress"></div><div id="badge">AIVI DARKNET</div><div id="topic">SUPPLY CHAIN</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'CYBER SECURITY • HINDI MEIN' not in html
    assert not re.search(r'[\u0900-\u097F]',html), 'Devanagari screen par aa gaya'
    open('index.html','w').write(html)
    json.dump({'starts':starts,'durs':durs,'total':total},open('timings.json','w'))
    json.dump(kinds,open('kinds.json','w'))
    # motion plan
    lines=['# Redis Long — Motion Plan (22 Dec 2026)','','Style 2 Dark Neon Terminal — technical supply-chain attack. Animation level: Redis Short demo (Boss lock).','',
           '| # | Title | Key word | Visual type | Motion (kya hilega, kab, kaise) |','|---|---|---|---|---|']
    motion_desc={'terminal':'terminal code lines poore scene scroll, scan band upar-neeche, icon pop + hilta','cards':'cards ek-ek pop, packet connection line par aata-jaata, beech card pulse','grid':'cells ek-ek jalte/pop, phir kuch cells pulse','counter':'number count-up, bars ek-ek badhte aur hilte','meter':'meter fill badhta, icon pop + hilta','pipeline':'boxes ek-ek pop, packet pipeline par travel, arrows hilte, aakhri box pulse','checklist':'card aata, ticks ek-ek pop, rows hilte','list':'rows ticks ek-ek pop','shield':'shield pop + pulse, checklist ticks ek-ek','door':'darwaza khulta-band, chaabi aage badhti + hilti, ring pulse','chain':'kade ek-ek pop, poori chain hilti','path':'packet lambi line par travel, vault card pulse','walls':'deewarein ek-ek khadi, phir pulse','ring':'icon pop + hilta, dashed ring ghoomta-badhta, orbit dots ghoomte'}
    for i,sc in enumerate(S):
        lines.append(f"| {sc['n']} | {META[i][0]} | {sc['kw']} | {META[i][3]} | {motion_desc[META[i][3]]} |")
    open('MOTION-PLAN-2026-12-22.md','w').write('\n'.join(lines)+'\n')
    print('html built total',round(total,1)); return starts,total

def mix_audio(starts,total):
    inputs=[];filters=[]
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n=len(starts)
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.09,atrim=0:{total:.2f}[mus]')
    whoosh_at=[starts[0]+0.15,starts[6],starts[14],starts[25],starts[35],starts[50]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.3,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),'-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed')

if __name__=='__main__':
    durs=make_voice(); starts,total=build_html(durs); mix_audio(starts,total)
