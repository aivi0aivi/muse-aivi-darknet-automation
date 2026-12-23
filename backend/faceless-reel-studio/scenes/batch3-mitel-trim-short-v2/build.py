# -*- coding: utf-8 -*-
"""Mitel Trim Short v2: a separate full-frame visual related to the key words of every sentence."""
import os, subprocess, json
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
T=json.load(open('timings.json')); STARTS,DURS,TOTAL=T['starts'],T['durs'],T['total']

CAPS=[
"Office phone = <b>hacker ka darwaza!</b>",
"Mitel mein kul <b>15 kamzoriyan</b>, 8 ka asal fayda uth raha hai.",
"Ye lab theory nahi, <b>hamle sach mein</b> ho rahe hain. CISA deadline <b>21 Dec 2026</b>.",
"Ye sirf call nahi, <b>conference, directory aur login</b> se juda hai.",
"Sabse badi khami <b>CVE-2026-146868, CVSS 9.9!</b> File upload se code chal sakta hai.",
"Dusri khami <b>CVE-2026-146888, CVSS 9.0</b> — conference mein bina login command injection.",
"Ek flaw mein <b>hard-coded credentials</b>, CVSS 6.5 — chhupa hua rasta.",
"Conference slides folder mein <b>web shell</b> daal diya gaya.",
"Web shell matlab <b>chhupa pichla darwaza</b> — domain credentials aur data ki koshish.",
"Shuruaat phone se, nishana <b>login aur data!</b>",
"Laptop update hota hai, <b>office phone ka patch bhool</b> jate hain.",
"Ab <b>fix checklist</b> suno, ghabrana nahi.",
"Pehle IT se poochho — Mitel hai kya, <b>version kya hai?</b>",
"MiCollab fix: <b>10.3 HF1, yani 10.3.0.105 ya upar</b>.",
"MiVoice Business fix: <b>SVI R2.1.0.9-6 ya upar</b>, check zaroor karo.",
"Download kaafi nahi, admin se <b>confirm karo</b> fix sach mein laga.",
"Backup lo, maintenance window mein patch lagao, <b>AWV internet par khula</b> mat rakho.",
"Slides folder check karo, <b>ajnabi file</b> toh nahi? Shak ho toh domain password badalwao.",
"Seekh simple hai — jo device dikhta nahi, <b>uska patch pehle bhoolte hain</b>.",
"Comment mein <b>PATCH</b> likho, IT wale ko bhejo, <b>AIVI DARKNET</b> ke saath safe raho!",
]
TITLES=[
"OFFICE PHONE<br><span class='red'>HACKER KA DARWAZA?</span>",
"15 KAMZORIYAN<br><span class='red'>8 LIVE EXPLOIT!</span>",
"LAB THEORY NAHI<br><span class='red'>HAMLE SACH MEIN!</span>",
"SIRF CALL NAHI<br><span class='cyan'>CONFERENCE + LOGIN</span>",
"CVE-2026-146868<br><span class='red'>CVSS 9.9!</span>",
"BINA LOGIN<br><span class='red'>GHUSPAITH!</span>",
"HARD-CODED<br><span class='red'>CHHUPA RASTA</span>",
"SLIDES FOLDER MEIN<br><span class='red'>WEB SHELL!</span>",
"WEB SHELL =<br><span class='red'>PICHLA DARWAZA</span>",
"PHONE SE SHURUAAT<br><span class='red'>DATA TAK NISHANA</span>",
"LAPTOP UPDATE, PAR<br><span class='red'>PHONE PATCH BHOOL?</span>",
"AB FIX<br><span class='cyan'>CHECKLIST SUNO</span>",
"IT SE POOCHHO<br><span class='cyan'>VERSION KYA HAI?</span>",
"MiCOLLAB FIX<br><span class='cyan'>10.3.0.105+</span>",
"MiVOICE FIX<br><span class='cyan'>R2.1.0.9-6+</span>",
"DOWNLOAD KAAFI NAHI<br><span class='cyan'>CONFIRM KARO!</span>",
"BACKUP + PATCH<br><span class='cyan'>AWV BAND RAKHO</span>",
"FOLDER CHECK KARO<br><span class='cyan'>PASSWORD BADLO</span>",
"JO DIKHTA NAHI<br><span class='red'>WAHI BHOOLTE HAIN</span>",
"COMMENT MEIN<br><span class='cyan'>PATCH LIKHO!</span>",
]

def tiles15():
    out=""
    for i in range(1,16):
        live = i<=8
        out+=f"<div class='tile {'live' if live else ''} r' data-d='{0.05+i*0.03:.2f}'>{i:02d}{' LIVE' if live else ''}</div>"
    return out
def participants():
    names=["Sales","HR","Support","Boss","IT","Accounts","Team","Guest"]
    return "".join(f"<div class='part r' data-d='{0.1+i*0.06:.2f}'><span class='ava'>{n[0]}</span>{n}</div>" for i,n in enumerate(names))
def keypad():
    return "".join(f"<div class='kp'>{k}</div>" for k in "123456789*0#")

SCENES=f"""
<div class="scene" id="sc0">
 <div class="desk r" data-d="0">
   <div class="console">
     <div class="cscreen"><div class="cline cyan">MiCollab</div><div class="cline">Conference: READY</div><div class="cline red">⚠ Bahar se access khula</div></div>
     <div class="kpad">{keypad()}</div>
     <div class="handset">☎</div>
   </div>
   <div class="door r" data-d=".3"><div class="doorlight"></div><div class="doorword">HACKER<br>ANDAR?</div><div class="knob"></div></div>
 </div>
 <div class="strip red-strip r" data-d=".55">Office desk ka phone = company ke andar ka rasta</div>
</div>

<div class="scene" id="sc1">
 <div class="panel r" data-d="0"><div class="phead">Mitel MiCollab + MiVoice Business</div>
 <div class="tiles">{tiles15()}</div>
 <div class="strip red-strip r" data-d=".6">15 kamzoriyan — 8 ka attackers asal fayda utha rahe hain</div></div>
</div>

<div class="scene" id="sc2">
 <div class="labcross r" data-d="0">LAB THEORY ✕</div>
 <div class="alertlist panel red-card r" data-d=".18">
   <div class="alert"><span class="dot"></span>Live hamla chal raha hai</div>
   <div class="alert"><span class="dot"></span>8 flaws asal mein exploit ho rahe</div>
   <div class="alert"><span class="dot"></span>Theory nahi — sach mein ho raha hai</div>
 </div>
 <div class="calendar r" data-d=".45"><div class="cal-top">CISA DEADLINE</div><div class="cal-day">21 DEC</div><div class="cal-yr">2026</div></div>
</div>

<div class="scene" id="sc3">
 <div class="hub r" data-d="0"><div class="hub-ic">☎</div><div>Office Phone System</div></div>
 <div class="linkline"></div>
 <div class="trio">
   <div class="tcard panel r" data-d=".2"><span class="tic">🎥</span>Conference<br><small>meeting room</small></div>
   <div class="tcard panel r" data-d=".38"><span class="tic">📇</span>Directory<br><small>saare contacts</small></div>
   <div class="tcard panel red-card r" data-d=".56"><span class="tic">🔐</span>Login<br><small>company account</small></div>
 </div>
 <div class="strip r" data-d=".72">Ek phone system, teen bade darwaze</div>
</div>

<div class="scene" id="sc4">
 <div class="upload panel red-card r" data-d="0">
   <div class="phead">File Upload</div>
   <div class="filechip r" data-d=".15">📄 khaas-file <span class="arrow">⬆ upload</span></div>
   <div class="termline type" data-d=".35" data-text="> upload ke baad code chal gaya..."></div>
   <div class="termline red type" data-d=".58" data-text="> system hacker ke kabze mein ⚠"></div>
 </div>
 <div class="gauge r" data-d=".3"><div class="gauge-num">9.9</div><div>CVSS — SABSE KHATARNAAK</div></div>
</div>

<div class="scene" id="sc5">
 <div class="conf panel r" data-d="0"><div class="phead">🎥 Live Conference — bina login?</div>
 <div class="parts">{participants()}</div>
 <div class="confid r" data-d=".5">Active Conference ID: <b>4821</b> <span class="red">(ye pata hona chahiye)</span></div></div>
 <div class="term panel red-card r" data-d=".62"><div class="type" data-d=".65" data-text="> command injection ghus gaya"></div></div>
</div>

<div class="scene" id="sc6">
 <div class="code panel r" data-d="0"><div class="phead">System ke andar ka code</div>
 <div class="codeline">username = <span class="yellow">"admin"</span></div>
 <div class="codeline hl r" data-d=".25">password = <span class="yellow">"****"</span> <span class="red">← andar hi likha hai!</span></div>
 <div class="codeline">access = <span class="cyan">hamesha khula</span></div></div>
 <div class="strip red-strip r" data-d=".55">Hard-coded credentials — CVSS 6.5, chhupa hua rasta</div>
</div>

<div class="scene" id="sc7">
 <div class="folder r" data-d="0"><div class="ftab">📁 Conference Slides</div>
 <div class="slides">
   <div class="slide r" data-d=".15">Slide 1<br>📊</div>
   <div class="slide r" data-d=".3">Slide 2<br>📈</div>
   <div class="slide evil r" data-d=".48">web-shell<br>⚠ ajnabi file</div>
   <div class="slide r" data-d=".62">Slide 3<br>🗂</div>
 </div></div>
 <div class="strip red-strip r" data-d=".72">Lupovis ke hisaab se slides folder mein web shells daale gaye</div>
</div>

<div class="scene" id="sc8">
 <div class="term panel red-card r" data-d="0"><div class="phead red">Web Shell Terminal — pichla darwaza</div>
 <div class="type" data-d=".12" data-text="$ shell khul gaya..."></div>
 <div class="type yellow" data-d=".38" data-text="> domain credentials dhoondho"></div>
 <div class="type" data-d=".6" data-text="> data nikaalne ki koshish..."></div></div>
 <div class="credlist panel r" data-d=".55">
   <div>👤 admin login <span class="red">nishana</span></div>
   <div>👤 staff login <span class="red">nishana</span></div>
   <div>🗄 company data <span class="red">nishana</span></div>
 </div>
</div>

<div class="scene" id="sc9">
 <div class="flow">
   <div class="fstep panel r" data-d="0"><span class="tic">☎</span>Office Phone<small>shuruaat yahan</small></div>
   <div class="farrow r" data-d=".22">➜</div>
   <div class="fstep panel red-card r" data-d=".35"><span class="tic">🔐</span>Login<small>credentials</small></div>
   <div class="farrow r" data-d=".55">➜</div>
   <div class="fstep panel red-card r" data-d=".68"><span class="tic">🗄</span>Data<small>poori company</small></div>
 </div>
 <div class="strip red-strip r" data-d=".8">Chhota phone, bada nishana!</div>
</div>

<div class="scene" id="sc10">
 <div class="duo">
  <div class="dcard panel r" data-d="0"><span class="tic">💻</span>Laptop<div class="ok">✔ Update ho gaya</div><div class="bar"><i style="width:100%"></i></div></div>
  <div class="dcard panel red-card r" data-d=".3"><span class="tic">☎</span>Office Phone<div class="red">✕ Patch bhool gaye</div><div class="bar redbar"><i style="width:18%"></i></div><div class="dust">PATCH?</div></div>
 </div>
 <div class="strip r" data-d=".62">Jo roz dikhta nahi, uska update reh jata hai</div>
</div>

<div class="scene" id="sc11">
 <div class="checklist panel r" data-d="0"><div class="phead cyan">✔ Fix Checklist</div>
  <div class="chk r" data-d=".15"><span class="box"></span>Version check karo</div>
  <div class="chk r" data-d=".32"><span class="box"></span>Patch lagwao</div>
  <div class="chk r" data-d=".49"><span class="box"></span>AWV internet par band</div>
  <div class="chk r" data-d=".66"><span class="box"></span>Folder + password check</div>
 </div>
 <div class="strip ok-strip r" data-d=".8">Ghabrana nahi — ek-ek step follow karo</div>
</div>

<div class="scene" id="sc12">
 <div class="duo">
  <div class="dcard panel r" data-d="0"><span class="tic">🧑‍💻</span>Office IT Wala<div class="ask">“Bhai, ek sawaal hai”</div></div>
  <div class="dcard panel r" data-d=".28"><span class="tic">☎</span>Mitel hai kya?<div class="verq">Version = <span class="yellow">?</span></div></div>
 </div>
 <div class="vcheck panel r" data-d=".55"><div class="phead">Version Check Screen</div>
 <div class="vrow">MiCollab version <span class="yellow">check karo</span></div>
 <div class="vrow">MiVoice version <span class="yellow">check karo</span></div></div>
</div>

<div class="scene" id="sc13">
 <div class="verpanel panel r" data-d="0"><div class="phead">MiCollab Update</div>
 <div class="vold r" data-d=".15">Purana version <span class="red">✕ khatra</span></div>
 <div class="varrow r" data-d=".35">⬇ patch lagao ⬇</div>
 <div class="vnew r" data-d=".52">10.3 HF1<br><span>10.3.0.105 ya upar ✔</span></div>
 <div class="bar bigbar r" data-d=".68"><i style="width:100%"></i></div></div>
</div>

<div class="scene" id="sc14">
 <div class="verpanel panel r" data-d="0"><div class="phead">MiVoice Business Update</div>
 <div class="vold r" data-d=".15">Purana version <span class="red">✕ khatra</span></div>
 <div class="varrow r" data-d=".35">⬇ patch lagao ⬇</div>
 <div class="vnew r" data-d=".52">SVI R2.1.0.9-6<br><span>ya usse upar ✔</span></div>
 <div class="scan r" data-d=".7">🔍 Version number dhyaan se mila kar dekho</div></div>
</div>

<div class="scene" id="sc15">
 <div class="dl panel r" data-d="0"><div class="phead">Patch Download</div>
 <div class="bar bigbar"><i style="width:100%"></i></div>
 <div class="dlrow">Download pura ✔ <span class="yellow">par ruko…</span></div></div>
 <div class="confirm r" data-d=".35"><div class="stamp2">CONFIRM KARO</div>
 <div class="strip ok-strip">Admin se poochho — fix sach mein lag gaya kya?</div></div>
</div>

<div class="scene" id="sc16">
 <div class="trio">
  <div class="tcard panel r" data-d="0"><span class="tic">🗄</span>Backup<small>pehle copy rakho</small><div class="ok">✔</div></div>
  <div class="tcard panel r" data-d=".22"><span class="tic">🕐</span>Maintenance<small>window mein patch</small><div class="ok">✔</div></div>
  <div class="tcard panel red-card r" data-d=".44"><span class="tic">🌐</span>Internet<small>AWV khula mat rakho</small><div class="red">✕ BAND</div></div>
 </div>
 <div class="awv panel r" data-d=".58"><div class="phead">AWV Panel — Audio • Web • Video Conferencing</div>
 <div class="awvrow"><span>🎙 Audio</span><span>💻 Web</span><span>🎥 Video</span><span class="gate">🚧 Gate Band</span></div></div>
</div>

<div class="scene" id="sc17">
 <div class="folder small r" data-d="0"><div class="ftab">🔍 Slides Folder Scan</div>
 <div class="slides">
   <div class="slide">Slide ✔</div><div class="slide evil r" data-d=".3">ajnabi file?<br>⚠ check</div><div class="slide">Slide ✔</div>
 </div></div>
 <div class="pwchange panel r" data-d=".5"><div class="phead">Domain Password Badlo</div>
 <div class="field">Purana password: ••••••••</div>
 <div class="field new r" data-d=".68">Naya password: •••••••••••• ✔</div></div>
</div>

<div class="scene" id="sc18">
 <div class="devrow">
  <div class="dev panel r" data-d="0">💻<small>Laptop</small></div>
  <div class="dev panel r" data-d=".15">📱<small>Mobile</small></div>
  <div class="dev panel red-card bigdev r" data-d=".35">☎<small>Office Phone</small><div class="patchbtn">PATCH PEHLE!</div></div>
  <div class="dev panel r" data-d=".55">🖥<small>PC</small></div>
 </div>
 <div class="strip red-strip r" data-d=".72">Jo device roz dikhta nahi, usi ka patch pehle bhoolte hain</div>
</div>

<div class="scene" id="sc19">
 <div class="comment panel r" data-d="0"><div class="phead">💬 Comment karo</div>
 <div class="ctype type" data-d=".15" data-text="PATCH"></div></div>
 <div class="shareflow r" data-d=".45"><span>📤 Video bhejo</span><span class="farrow">➜</span><span>🧑‍💻 Office IT wala</span></div>
 <div class="subbtn r" data-d=".65">AIVI DARKNET ▶ SUBSCRIBE</div>
</div>
"""

CSS=r"""
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#02030a;font-family:SansB,sans-serif;color:#eaf9ff}
#bg{position:absolute;inset:0;background:radial-gradient(ellipse 900px 700px at 15% 30%,rgba(0,90,255,.35),transparent 60%),radial-gradient(ellipse 900px 700px at 88% 62%,rgba(255,30,60,.30),transparent 60%),linear-gradient(180deg,#03061a,#010208 60%,#05010d)}
#grid{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px),repeating-linear-gradient(90deg,rgba(0,229,255,.07) 0 2px,transparent 2px 90px)}
#progress{position:absolute;top:0;left:0;height:10px;width:1080px;background:linear-gradient(90deg,#00e5ff,#ff2a3c);transform-origin:left;z-index:60;box-shadow:0 0 18px #00e5ff}
#badge{position:absolute;top:50px;left:56px;z-index:60;font-size:36px;letter-spacing:3px;color:#aef3ff;text-shadow:0 0 16px #00c8ff}
#badge i{display:inline-block;width:20px;height:20px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 16px #ff2a3c;margin-right:14px}
#topic{position:absolute;top:122px;left:56px;z-index:60;font-size:30px;color:#7df3ff;border:2px solid rgba(0,229,255,.6);padding:10px 26px;border-radius:999px;background:rgba(0,40,70,.55)}
#title{position:absolute;top:205px;left:30px;right:30px;text-align:center;z-index:55;font-family:Cond;text-transform:uppercase;line-height:.98;font-size:108px;text-shadow:0 0 26px rgba(0,200,255,.8),0 6px 30px #000}
#title .red{color:#ff4657;text-shadow:0 0 26px rgba(255,42,60,.95),0 6px 30px #000}
#title .cyan{color:#3df2ff}
.scene{position:absolute;left:0;right:0;top:470px;height:810px;z-index:40;display:none;padding:0 56px}
#caption{position:absolute;top:1315px;left:0;right:0;text-align:center;z-index:55;padding:0 44px}
#caption span{display:inline-block;background:rgba(2,12,26,.9);border:2px solid rgba(0,229,255,.45);font-size:47px;line-height:1.28;padding:20px 36px;border-radius:26px;max-width:960px;box-shadow:0 0 26px rgba(0,180,255,.3)}
#caption b{color:#ffe93c}
.panel{background:rgba(3,18,38,.94);border:3px solid rgba(0,229,255,.55);border-radius:34px;box-shadow:0 0 44px rgba(0,180,255,.35),inset 0 0 60px rgba(0,80,160,.25);padding:38px 42px}
.red-card{border-color:rgba(255,60,80,.75);box-shadow:0 0 44px rgba(255,40,60,.4)}
.phead{font-size:46px;color:#7df3ff;margin-bottom:26px}
.red{color:#ff5566}.cyan{color:#3df2ff}.yellow{color:#ffe93c}.ok{color:#37f5c8}
.strip{margin-top:26px;text-align:center;font-size:43px;line-height:1.28;padding:20px 28px;border-radius:26px;background:rgba(0,50,90,.75);border:2px solid rgba(0,229,255,.5)}
.red-strip{background:rgba(90,0,18,.72);border-color:rgba(255,60,80,.7)}
.ok-strip{background:rgba(0,70,45,.72);border-color:rgba(55,245,200,.6)}
.desk{display:flex;gap:36px;align-items:stretch}
.console{flex:1.35;background:linear-gradient(160deg,#0a1a3a,#160a2e);border:4px solid rgba(0,229,255,.7);border-radius:40px;padding:26px;box-shadow:0 0 54px rgba(0,180,255,.45);position:relative}
.cscreen{background:#02140f;border:3px solid #37f5c8;border-radius:22px;padding:20px 24px;font-family:monospace;font-size:36px;line-height:1.45;color:#37f5c8}
.kpad{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}
.kp{background:rgba(255,255,255,.1);border:2px solid rgba(0,229,255,.45);border-radius:16px;text-align:center;font-size:38px;padding:12px 0}
.handset{position:absolute;right:-24px;top:-64px;font-size:120px;text-shadow:0 0 40px rgba(0,220,255,.9);transform:rotate(-18deg)}
.door{flex:1;background:linear-gradient(180deg,#2a0512,#12020a);border:5px solid #ff2a3c;border-radius:26px;box-shadow:0 0 54px rgba(255,40,60,.55),inset 0 0 70px rgba(255,0,40,.35);position:relative;text-align:center;padding-top:110px}
.doorlight{width:44px;height:44px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 40px #ff2a3c;margin:0 auto 40px}
.doorword{font-family:Cond;font-size:84px;line-height:1;color:#ff4657;text-shadow:0 0 30px rgba(255,42,60,.9)}
.knob{width:34px;height:34px;border-radius:50%;background:#ffe93c;box-shadow:0 0 26px #ffe93c;position:absolute;right:34px;top:55%}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.tile{background:rgba(0,60,110,.65);border:2px solid rgba(0,229,255,.5);border-radius:18px;text-align:center;font-size:42px;padding:24px 0}
.tile.live{background:rgba(120,0,24,.8);border-color:#ff4657;color:#ffd7dc;box-shadow:0 0 24px rgba(255,40,60,.45)}
.labcross{text-align:center;font-family:Cond;font-size:76px;color:#5b7a94;text-decoration:line-through;text-decoration-color:#ff2a3c;text-decoration-thickness:10px}
.alertlist{margin-top:34px}
.alert{font-size:43px;line-height:1.4;padding:12px 0;border-bottom:2px dashed rgba(255,90,110,.4)}
.dot{display:inline-block;width:26px;height:26px;border-radius:50%;background:#ff2a3c;box-shadow:0 0 22px #ff2a3c;margin-right:22px}
.calendar{margin:28px auto 0;width:560px;text-align:center;background:rgba(3,18,38,.95);border:4px solid #ffe93c;border-radius:34px;overflow:hidden;box-shadow:0 0 44px rgba(255,220,0,.4)}
.cal-top{background:#c4002e;font-size:42px;letter-spacing:3px;padding:20px}
.cal-day{font-family:Cond;font-size:104px;line-height:1.05;color:#ffe93c}
.cal-yr{font-size:54px;padding-bottom:26px;color:#7df3ff}
.hub{width:620px;margin:0 auto;text-align:center;background:rgba(3,18,38,.95);border:4px solid rgba(0,229,255,.7);border-radius:36px;padding:30px;font-size:48px;box-shadow:0 0 48px rgba(0,180,255,.45)}
.hub-ic{font-size:80px}
.linkline{width:8px;height:64px;margin:0 auto;background:repeating-linear-gradient(180deg,#00e5ff 0 14px,transparent 14px 28px)}
.trio{display:flex;gap:28px}
.tcard{flex:1;text-align:center;font-size:46px;line-height:1.3;padding:36px 16px}
.tcard small{display:block;font-size:34px;color:#9fd8f2;margin-top:10px}
.tic{font-size:78px;display:block;margin-bottom:16px}
.upload .filechip{font-size:52px;background:rgba(255,220,0,.12);border:3px dashed #ffe93c;border-radius:22px;padding:28px;text-align:center}
.arrow{color:#ffe93c}
.termline,.term .type{font-family:monospace;font-size:44px;line-height:1.6;color:#37f5c8;margin-top:24px}
.gauge{margin:38px auto 0;width:700px;text-align:center;background:rgba(90,0,18,.8);border:4px solid #ff4657;border-radius:36px;padding:30px;font-size:42px;box-shadow:0 0 48px rgba(255,40,60,.5)}
.gauge-num{font-family:Cond;font-size:170px;line-height:1;color:#ff4657;text-shadow:0 0 36px rgba(255,42,60,.9)}
.parts{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.part{background:rgba(0,60,110,.6);border:2px solid rgba(0,229,255,.45);border-radius:22px;text-align:center;font-size:33px;padding:12px 4px}
.ava{display:flex;align-items:center;justify-content:center;width:56px;height:56px;border-radius:50%;background:linear-gradient(135deg,#0077ff,#00e5ff);font-size:44px;margin:0 auto 12px;box-shadow:0 0 26px rgba(0,200,255,.6)}
.confid{margin-top:18px;font-size:40px;text-align:center}
.confid b{color:#ffe93c;font-size:58px}
.term{margin-top:32px;font-family:monospace;font-size:44px;line-height:1.6;color:#37f5c8}
.code .codeline{font-family:monospace;font-size:48px;line-height:1.7;padding:14px 20px;border-radius:16px}
.code .hl{background:rgba(255,40,60,.18);border:2px solid rgba(255,60,80,.65)}
.folder{background:linear-gradient(180deg,#3a2a05,#1c1402);border:4px solid #ffe93c;border-radius:36px;padding:36px;box-shadow:0 0 48px rgba(255,220,0,.35)}
.ftab{font-size:50px;color:#ffe93c;margin-bottom:30px}
.slides{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.slide{background:#0a1a3a;border:3px solid rgba(0,229,255,.55);border-radius:22px;text-align:center;font-size:40px;line-height:1.5;padding:44px 6px}
.slide.evil{background:rgba(120,0,24,.85);border-color:#ff4657;color:#ffd7dc;box-shadow:0 0 34px rgba(255,40,60,.6)}
.credlist{margin-top:32px;font-size:48px;line-height:1.85}
.credlist span{float:right;font-size:40px}
.flow{display:flex;align-items:center;gap:18px;margin-top:50px}
.fstep{flex:1;text-align:center;font-size:48px;line-height:1.3;padding:44px 10px}
.fstep small{display:block;font-size:34px;color:#9fd8f2;margin-top:10px}
.farrow{font-size:76px;color:#ffe93c;text-shadow:0 0 26px rgba(255,220,0,.8)}
.duo{display:flex;gap:32px}
.dcard{flex:1;text-align:center;font-size:50px;line-height:1.4;padding:42px 24px;position:relative}
.bar{height:34px;background:rgba(255,255,255,.14);border-radius:999px;margin-top:28px;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#00c896,#37f5c8);border-radius:999px}
.redbar i{background:linear-gradient(90deg,#ff2a3c,#ff7a3c)}
.bigbar{height:44px}
.dust{position:absolute;top:26px;right:26px;background:#ff2a3c;border-radius:14px;font-size:38px;padding:8px 22px;transform:rotate(6deg);box-shadow:0 0 28px rgba(255,40,60,.7)}
.ask,.verq{font-size:44px;color:#ffe93c;margin-top:18px}
.vcheck{margin-top:34px}
.vrow{font-size:48px;line-height:1.7;border-bottom:2px dashed rgba(0,229,255,.35);padding:12px 0}
.vrow span{float:right}
.checklist .chk{font-size:54px;line-height:1.55;padding:20px 0;border-bottom:2px dashed rgba(0,229,255,.3)}
.box{display:inline-block;width:48px;height:48px;border:4px solid #37f5c8;border-radius:12px;margin-right:28px;vertical-align:-6px}
.verpanel{text-align:center}
.vold{font-size:52px;color:#9fd8f2}
.varrow{font-size:52px;color:#ffe93c;margin:28px 0}
.vnew{font-family:Cond;font-size:118px;line-height:1.05;color:#37f5c8;text-shadow:0 0 34px rgba(55,245,200,.75)}
.vnew span{font-size:56px;font-family:SansB}
.scan{margin-top:34px;font-size:46px;color:#ffe93c}
.dlrow{font-size:50px;margin-top:30px;text-align:center}
.confirm{text-align:center;margin-top:44px}
.stamp2{display:inline-block;border:7px solid #37f5c8;color:#37f5c8;font-family:Cond;font-size:96px;padding:10px 48px;transform:rotate(-6deg);border-radius:18px;text-shadow:0 0 28px rgba(55,245,200,.8);box-shadow:0 0 36px rgba(55,245,200,.4)}
.awv{margin-top:32px}
.awvrow{display:flex;gap:20px;justify-content:space-between;font-size:42px}
.awvrow span{background:rgba(0,60,110,.65);border:2px solid rgba(0,229,255,.5);border-radius:18px;padding:22px 26px}
.awvrow .gate{background:rgba(120,0,24,.8);border-color:#ff4657;color:#ffd7dc}
.folder.small .slides{grid-template-columns:repeat(3,1fr)}
.pwchange{margin-top:32px}
.field{background:rgba(255,255,255,.08);border:2px solid rgba(255,255,255,.35);border-radius:20px;padding:26px;font-size:44px;margin:22px 0}
.field.new{border-color:#37f5c8;color:#37f5c8}
.devrow{display:flex;gap:26px;align-items:center;margin-top:40px}
.dev{flex:1;text-align:center;font-size:100px;padding:40px 8px}
.dev small{display:block;font-size:36px;margin-top:14px}
.bigdev{flex:1.5;font-size:150px}
.patchbtn{margin-top:24px;background:linear-gradient(90deg,#ff2a3c,#ff7a3c);border-radius:18px;font-size:44px;padding:20px 6px;box-shadow:0 0 34px rgba(255,60,60,.65)}
.comment{text-align:center}
.ctype{font-family:Cond;font-size:190px;line-height:1.1;color:#ffe93c;text-shadow:0 0 40px rgba(255,220,0,.85);min-height:210px}
.shareflow{display:flex;justify-content:center;align-items:center;gap:30px;font-size:50px;margin-top:44px}
.subbtn{width:820px;margin:52px auto 0;text-align:center;font-family:Cond;font-size:80px;padding:34px 0;border-radius:28px;background:linear-gradient(90deg,#ff2a3c,#c4002e);box-shadow:0 0 54px rgba(255,42,60,.7)}
"""

HTML="""<!doctype html><html><head><meta charset="UTF-8"><style>__CSS__</style></head><body>
<div id="bg"></div><div id="grid"></div><div id="progress"></div>
<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">OFFICE PHONE HACK • MITEL</div>
<div id="title"></div>
__SCENES__
<div id="caption"><span></span></div>
<script>
const STARTS=__STARTS__,DURS=__DURS__,TOTAL=__TOTAL__,CAPS=__CAPS__,TITLES=__TITLES__;
const clamp=x=>Math.max(0,Math.min(1,x));
const ease=x=>1-Math.pow(1-clamp(x),3);
window.renderAt=function(t){
 document.getElementById('progress').style.transform='scaleX('+(t/TOTAL)+')';
 let idx=0;for(let i=0;i<STARTS.length;i++)if(t>=STARTS[i])idx=i;
 const p=clamp((t-STARTS[idx])/Math.max(DURS[idx],0.1));
 const ttl=document.getElementById('title');ttl.innerHTML=TITLES[idx];
 const tp=ease(p*4);ttl.style.transform='scale('+(0.85+0.15*tp)+')';ttl.style.opacity=tp;
 document.querySelector('#caption span').innerHTML=CAPS[idx];
 for(let i=0;i<20;i++){
  const sc=document.getElementById('sc'+i);
  sc.style.display=(i===idx)?'block':'none';
  if(i!==idx)continue;
  sc.style.transform='scale('+(1+0.04*p)+')';
  sc.querySelectorAll('.r').forEach(el=>{
   const d=parseFloat(el.dataset.d||0),q=ease((p-d)/0.2);
   el.style.opacity=q;
   el.style.transform='translateY('+((1-q)*64)+'px) scale('+(0.9+0.1*q)+')';
  });
  sc.querySelectorAll('.type').forEach(el=>{
   const d=parseFloat(el.dataset.d||0),full=el.dataset.text;
   const n=Math.floor(clamp((p-d)/0.18)*full.length);
   el.textContent=full.slice(0,n)+(n<full.length&&n>0?'▌':'');
  });
 }
};
window.__ready=true;
</script></body></html>"""

def mix_audio():
    inputs,filters=[],[];n=len(STARTS)
    for i,st in enumerate(STARTS):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    inputs+=['-stream_loop','-1','-i','../../assets/music/soft-pad-night.mp3']
    filters.append(f'[{n}:a]volume=0.10,atrim=0:{TOTAL:.2f}[mus]')
    whoosh=[STARTS[1],STARTS[4],STARTS[7],STARTS[11],STARTS[16],STARTS[19]]
    for j,wt in enumerate(whoosh):
        inputs+=['-i','../../assets/sfx/whoosh.mp3']
        filters.append(f'[{n+1+j}:a]volume=0.28,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{TOTAL:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),
        '-map','[out]','-c:a','aac','-b:a','160k','audio/final.m4a'],check=True)
    print('audio mixed, total',TOTAL)

if __name__=='__main__':
    assert len(CAPS)==20 and len(TITLES)==20
    html=(HTML.replace('__CSS__',CSS).replace('__SCENES__',SCENES)
        .replace('__STARTS__',json.dumps(STARTS)).replace('__DURS__',json.dumps(DURS))
        .replace('__TOTAL__',str(TOTAL)).replace('__CAPS__',json.dumps(CAPS))
        .replace('__TITLES__',json.dumps(TITLES)))
    assert 'CYBER SECURITY' not in html and 'HINDI MEIN' not in html
    open('index.html','w').write(html);print('html built')
    mix_audio()
