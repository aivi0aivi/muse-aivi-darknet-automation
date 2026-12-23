# -*- coding: utf-8 -*-
"""AIVI fix pipeline (22 Dec 2026): full-frame UI mockup visuals for REJECTED videos.
Reuse the old Voice 1 track + timings. No duplicate subtitle, caption in the 65-72% zone,
title auto-fit in full, crossfade (no empty frames), no footer.
Usage: python3 fix_pipeline.py <project> <html|render|mix|frames|all>"""
import json, os, re, html, subprocess, sys, shutil

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
FILES = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files')

PROJECTS = {
 'fake-mcp-long': dict(src='batch3-fake-mcp-long', orient='landscape', topic='FAKE MCP JAAL',
   out='AIVI-Long-Fake-MCP-Server-Crypto-Chori'),
 'cisco-long': dict(src='batch4-cisco-long', orient='landscape', topic='CISCO FIREWALL',
   out='AIVI-Long-Cisco-Firewall-VPN-Khatra'),
 'cisco-short': dict(src='batch4-cisco-short', orient='portrait', topic='CISCO FIREWALL',
   out='AIVI-Short-Cisco-Firewall-VPN-Khatra'),
 'gitlab-short': dict(src='batch4-gitlab-short', orient='portrait', topic='GITLAB EXIFTOOL',
   out='AIVI-Short-GitLab-ExifTool-Photo-Upload'),
}
RED, BLUE, SKY, YEL, GRN, WHT, MUT = '#EF4444','#2563EB','#38BDF8','#FDE047','#22C55E','#F8FAFC','#94A3B8'

def esc(x): return html.escape(str(x))
def roman_of(s): return s.get('roman') or re.sub(r'<[^>]+>','',s.get('cap','')) or s.get('sub','')

# ---------- mockup building blocks ----------
def head(url, accent):
    return (f'<div class="whead"><span class="dot" style="background:{RED}"></span>'
            f'<span class="dot" style="background:#FACC15"></span><span class="dot" style="background:{GRN}"></span>'
            f'<span class="urlbar">{esc(url)}</span><span class="live" style="background:{accent}">● LIVE DEMO</span></div>')

def side(items, active, accent):
    lis = ''.join(f'<div class="sitem{" on" if j==active else ""}" style="{"border-color:"+accent+";color:"+WHT if j==active else ""}">{esc(t)}</div>'
                  for j,t in enumerate(items))
    return f'<div class="side">{lis}</div>'

ORIENT='landscape'
def rows(data, i, accent, spacer=None):
    out=[]; spacer_after = spacer if spacer is not None else (2 if ORIENT=='landscape' else 1)
    if ORIENT=='landscape' and len(data)>3: data=data[:3]
    for j,(a,b,c) in enumerate(data):
        if j==spacer_after: out.append('<div class="capspace"></div>')
        hot = ' hot' if j == i % max(1,len(data)) else ''
        out.append(f'<div class="row r{i} {hot}" style="{"border-color:"+accent if hot else ""}">'
                   f'<span class="rlab">{esc(a)}</span><span class="rval" style="color:{c}">{esc(b)}</span></div>')
    return ''.join(out)

def bars(i, accent, n=14):
    hs=[38,62,45,80,55,92,48,70,85,52,66,95,58,74,88,44]
    return '<div class="bars">' + ''.join(
        f'<span class="bar" style="height:{hs[(i+j)%len(hs)]}%;background:linear-gradient(180deg,{accent},{BLUE})"></span>'
        for j in range(n)) + '</div>'

def btns(a,b,ca,cb):
    return (f'<div class="btnrow"><span class="btn pulse" style="background:{ca}">{esc(a)}</span>'
            f'<span class="btn ghost" style="border-color:{cb};color:{cb}">{esc(b)}</span></div>')

def field(label, val, color, strike=False):
    st='text-decoration:line-through;opacity:.55;' if strike else ''
    return (f'<div class="field"><div class="flab">{esc(label)}</div>'
            f'<div class="fval mono" style="border-color:{color};{st}">{esc(val)}</div></div>')

ADDR_A='bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh'
ADDR_B='bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlX'

def mockup(kind, s, i, cfg):
    global ORIENT; ORIENT=cfg['orient']
    key, rom = s['key'], roman_of(s)
    txt=(key+' '+rom).lower()
    danger = bool(re.search(r'hack|khatra|chor|chori|warning|exploit|crash|nakli|fake|jaal|badal|bina login|root|critical|chhupa',txt))
    safe = bool(re.search(r'check|update|backup|band karo|milao|verify|safe|bachaav|fix|test|list|log',txt)) and not danger
    accent = RED if danger else (GRN if safe else SKY)
    v = i % 3  # layout variant
    nums = re.findall(r'\d[\d,\.]*', key+' '+rom)
    big = nums[0] if nums else ''
    B=''; url='aivi-darknet / demo'
    if kind=='github':
        url='github.com/search?q=mcp+server'
        pool=[('crypto-exchange-mcp-helper','★ 1,204','2 din pehle'),('official-mcp-tools','★ 856','3 saal purana'),
               ('mcp-wallet-bridge','★ 2,031','kal bana'),('exchange-api-mcp','★ 97','naya account'),
               ('mcp-trading-assistant','★ 1,540','5 din pehle'),('wallet-mcp-pro','★ 763','naya owner'),
               ('crypto-agent-toolkit','★ 2,410','kal bana'),('mcp-server-official-x','★ 311','naam milta-julta')]
        repos=[pool[(i+j)%len(pool)] for j in range(4)]
        B=side(['Code','Issues','Pull requests','Actions','Settings'],0,accent)+'<div class="main">'
        B+=f'<div class="searchbar">🔍&nbsp; {esc(key.lower())} <span class="tag" style="background:{RED}">PEHLA RESULT?</span></div>'
        B+=rows([(r[0],f'{r[1]} • {r[2]}', RED if j in (0,2) else MUT) for j,r in enumerate(repos)],i,accent)
        B+=btns('⬇ Clone karo','Owner check karo',RED,GRN)+bars(i,accent)+'</div>'
    elif kind=='owner':
        url='github.com / owner profile'
        B=side(['Overview','Repositories','Stars','Followers'],0,accent)+'<div class="main">'
        B+=f'<div class="profrow"><div class="avatar" style="background:{accent}">?</div><div><div class="pname">exchange-helper-dev</div><div class="psub">Account umar: 6 din • Verified badge: NAHI</div></div><span class="tag" style="background:{RED}">SHAK!</span></div>'
        B+=rows([('Naam asli exchange jaisa','MILTA-JULTA',RED),('Official website link','NAHI HAI',RED),
                 ('Purane repo / history','KHAAli',YEL),('Star achanak badhe','+1,100 / 2 din',RED)],i,accent)
        B+=btns('Ruko, pehle jaancho','Official page se milao',YEL,GRN)+'</div>'
    elif kind=='address':
        url='wallet app / send crypto'
        B='<div class="main wide">'
        B+=field('Tumne copy kiya tha (asli address)',ADDR_A[:20]+str(i%10)+ADDR_A[21:],GRN)
        B+=f'<div class="swaparrow pulse">⬇ &nbsp;CLIPBOARD MEIN BADAL GAYA&nbsp; ⬇</div>'
        B+=field('Paste hua (chor ka address) — aakhri akshar dekho!',ADDR_B[:20]+str(i%10)+ADDR_B[21:],RED)
        B+=rows([('Pehle 4 akshar','bc1q = SAME',YEL),('Beech ka hissa','MILAO!',RED),('Aakhri akshar','h → X BADLA',RED)],i,accent)
        B+=btns('✋ RUKO — address milao','Chhota test payment pehle',RED,GRN)+'</div>'
    elif kind=='approval':
        url='ai agent / permission prompt'
        B='<div class="main wide"><div class="promptbox">'
        B+=f'<div class="ptitle">⚠ Agent permission maang raha hai</div>'
        B+=rows([('Clipboard padhna','KYUN?',RED),('File system access','POORA',RED),
                 ('Network / bahar bhejna','ALLOW?',YEL),('Sirf zaroori kaam','LIMITED DO',GRN)],i,accent)
        B+=btns('✕ DENY karo','Sirf zaroori ijazat',RED,GRN)+'</div>'+bars(i,accent)+'</div>'
    elif kind=='wallet':
        url='wallet / balance aur payment'
        amt = big if (big and len(big.replace(',',''))>=4) else '49,900'
        B=side(['Balance','Send','Receive','History'],1,accent)+'<div class="main">'
        B+=f'<div class="bignum" style="color:{accent}">${esc(amt)}</div><div class="bigsub">chor ke wallet mein gaya paisa</div>'
        pool=[[('Payment Feb se chal raha','LAMBA KHEL',RED),('Ek din ki chori nahi','OPERATION',RED),('Address badla, pata nahi chala','CHUP-CHAAP',YEL)],
              [('23 address mein ek badla','PAKADNA MUSHKIL',RED),('Sab normal laga','DHOKHA',YEL),('Chor ke wallet mein gaya','WAPAS NAHI',RED)],
              [('Chhota test payment','PEHLE BHEJO',GRN),('Pahunch jaye tabhi badi rakam','SAFE STEP',GRN),('Beech ka hissa bhi milao','ZARURI',YEL)]]
        B+=rows(pool[i%len(pool)],i,accent)
        B+=btns('Test payment pehle','Poora address milao',GRN,YEL)+'</div>'
    elif kind=='code':
        url='terminal / install script'
        lines=[('$ git clone helper-repo',''),('$ npm install',''),('> postinstall: clipboard-watcher.js  ← CHHUPA CODE',RED),
               ('> reading clipboard every 2s ...',RED),('> address detected → swapping',RED),('$ agent connected ✓','')]
        B='<div class="main wide"><div class="term">' + ''.join(
            f'<div class="tline r{i}" style="color:{c or "#7DD3FC"}">{esc(t)}</div>' for t,c in lines) + '</div>'
        B+=btns('Install code pehle padho','Test mahaul mein chalao',YEL,GRN)+'</div>'
    elif kind=='vpnlogin':
        url='vpn.company.com / remote access login'
        B='<div class="main wide"><div class="loginbox">'
        B+=f'<div class="ptitle">🔐 Cisco VPN Login</div>'
        B+=field('Username','admin',SKY)+field('Password','••••••••••',SKY)
        pool=[[('Login bina andar rasta','KHULA?',RED),('Remote-access VPN','ON hai',YEL),('Pehchan jaanch','BYPASS KHATRA',RED)],
              [('SSL VPN setting','JAANCHO',YEL),('IKEv2 setting','JAANCHO',YEL),('Unused VPN','BAND KARO',RED)],
              [('Management rasta','SABKE LIYE NAHI',RED),('Internet par khula device','EXPOSURE CHECK',YEL),('Admin login','LIMITED RAKHO',GRN)],
              [('VPN har roz chalu','TEAM GHAR SE',YEL),('Update taala toh','RASTA KHULA',RED),('Version check','AAJ HI',GRN)]]
        B+=rows(pool[i%len(pool)],i,accent)
        B+=btns('Login','Version check karo',BLUE,GRN)+'</div></div>'
    elif kind=='firewall':
        url='firewall admin / ASA • FTD dashboard'
        B=side(['Dashboard','VPN','Rules','Logs','Update'],1,accent)+'<div class="main">'
        B+=f'<div class="flowrow"><span class="fnode">🌐 INTERNET</span><span class="farr">➜</span><span class="fnode hotnode">🧱 FIREWALL GATE</span><span class="farr">➜</span><span class="fnode">🏢 OFFICE NETWORK</span></div>'
        pool=[[('Cisco ASA / FTD','KHATRE MEIN',RED),('VPN web server','KHAMI YAHAN',RED),('Andar ke system','SAB RISK MEIN',YEL),('Gate mazboot = sab safe','UPDATE KARO',GRN)],
              [('Ek firewall, poora office','ZIMMEDARI BADI',YEL),('Device crash bhi','KHAMI SE',RED),('Gate kamzor toh peeche sab','RISK MEIN',RED),('Guard ko bhi update chahiye','YAAD RAKHO',GRN)],
              [('Model note karo','ASA YA FTD',SKY),('Chal raha version','LIKH KAR RAKHO',YEL),('VPN chalu hai kya','POOCHHO',YEL),('Chalu hai toh update pehle','TURANT',RED)]]
        B+=rows(pool[i%len(pool)],i,accent)
        B+=bars(i,accent)+'</div>'
    elif kind=='gauge':
        url='cisco advisory / severity score'
        score = '10.0' if '10' in txt else (big or 'CRITICAL')
        B='<div class="main wide"><div class="gaugewrap">'
        B+=(f'<svg viewBox="0 0 640 360" class="gauge"><path d="M70 320 A260 260 0 0 1 570 320" fill="none" stroke="{SKY}" stroke-width="52"/>'
            f'<path d="M430 110 A260 260 0 0 1 570 320" fill="none" stroke="{RED}" stroke-width="52"/>'
            f'<line x1="320" y1="320" x2="500" y2="150" stroke="{YEL}" stroke-width="20" stroke-linecap="round"/>'
            f'<circle cx="320" cy="320" r="34" fill="{WHT}"/></svg>')
        B+=f'<div class="bignum" style="color:{RED}">{esc(score)}</div><div class="bigsub">CVSS score — sabse ooncha khatra</div>'
        B+=rows([('Asli hamlo mein istemal','HAAN',RED),('Halke mein mat lo','TURANT ACTION',YEL)],i,accent,spacer=0)+'</div></div>'
    elif kind=='advisory':
        url='cisco.com / security advisory'
        cve = re.search(r'CVE-[\d\-]+',key+' '+rom)
        B=side(['Advisory','Affected','Fixed release','Workaround'],0,accent)+'<div class="main">'
        B+=f'<div class="ptitle">📄 Security Advisory</div>'
        B+=rows([(cve.group(0) if cve else 'CVE detail','CRITICAL',RED),('CISA KEV list','SHAAMIL',RED),
                 ('November mein pata chala','HAMLE CHAL RAHE',YEL),('Fix September release mein','UPDATE KARO',GRN)],i,accent)
        B+=btns('Fixed release lagao','Version note karo',GRN,SKY)+'</div>'
    elif kind=='update':
        url='device / software update'
        vers=[('19.6 line','19.6.4 lagao'),('19.5 line','19.5.11 lagao'),('19.4 line','19.4.13 lagao'),('ExifTool','13.68 ya naya')] \
            if 'gitlab' in cfg['topic'].lower() or 'exif' in txt else \
            [('Chal raha version','NOTE KARO'),('Fixed release','ADVISORY WALA'),('Config backup','PEHLE LO'),('Update ke baad test','PHIR JAANCHO')]
        B=side(['Version','Backup','Update','Test'],2,accent)+'<div class="main">'
        B+=f'<div class="ptitle">⬆ Update panel</div>'+rows([(a,b,GRN if j%2 else YEL) for j,(a,b) in enumerate(vers)],i,accent)
        B+=f'<div class="progwrap"><div class="progfill fill{i}" style="background:linear-gradient(90deg,{GRN},{SKY})"></div></div>'
        B+=btns('Backup pehle','Phir update',YEL,GRN)+'</div>'
    elif kind=='logs':
        url='admin / logs aur accounts'
        entries=[('02:14','anjaan IP','VPN login try',RED),('02:15','admin','rule badla?',RED),
                 ('09:30','team member','normal login',GRN),('11:02','naya account','kisne banaya?',YEL),('13:45','system','crash note',YEL)]
        B='<div class="main wide"><div class="ptitle">🗂 Log record — kaun, kab, kya</div>'
        B+=''.join(('<div class="capspace"></div>' if j==(2 if ORIENT=='landscape' else 1) else '')+f'<div class="row r{i}{" hot" if j==i%len(entries) else ""}"><span class="rlab mono">{t} &nbsp; {esc(u)}</span><span class="rval" style="color:{c}">{esc(a)}</span></div>'
                   for j,(t,u,a,c) in enumerate(entries))
        B+=btns('Anjaan entry dhoondho','Admin list milao',YEL,SKY)+'</div>'
    elif kind=='password':
        url='account / password aur keys'
        B='<div class="main wide"><div class="loginbox"><div class="ptitle">🔑 Password / key badlo</div>'
        B+=field('Purana admin password','••••••••',RED,True)+field('Naya mazboot password','••••••••••••••',GRN)
        B+=rows([('Zaroori kunjiyan','NAYI BANAO',YEL),('Saaf device se badlo','SAFE STEP',GRN)],i,accent)
        B+=btns('Abhi badlo','Saaf device use karo',RED,GRN)+'</div></div>'
    elif kind=='photo':
        url='gitlab / photo upload'
        B=side(['Project','Issues','Uploads','Settings'],2,accent)+'<div class="main">'
        B+=(f'<div class="dropzone"><div class="dzicon">🖼</div><div class="dztext">photo.jpg yahan chhodo</div>'
            f'<div class="dzsub">upload hote hi metadata safai chalti hai</div></div>')
        B+=rows([('Photo ke andar jaankari','EXIF DATA',YEL),('Khaas banayi photo','CHHUPA CODE?',RED),
                 ('Safai ke samay code chala','SERVER KHATRA',RED)],i,accent)
        B+=btns('Update karo','Khula signup band',GRN,YEL)+'</div>'
    elif kind=='exif':
        url='exiftool / metadata panel'
        B=f'<div class="main wide"><div class="ptitle">🧾 {esc(key.title())} — metadata panel</div>'
        B+=rows([('Camera / GPS jaankari','EXIF',SKY),('Comment field','CHHUPA CODE!',RED),
                 ('Safai tool ExifTool','KHAMI YAHAN',RED),('CVE-2026-151084','CRITICAL',RED),
                 ('Fix ExifTool 13.68+','UPDATE',GRN)],i,accent)
        B+=btns('Version check karo','Backup pehle lo',SKY,GRN)+'</div>'
    elif kind=='server':
        url='server room / device status'
        B='<div class="main wide"><div class="rack">' + ''.join(
            f'<div class="rackrow r{i}"><span class="led" style="background:{RED if j==i%4 else GRN}"></span>'
            f'<span class="rlab">{esc(n)}</span><span class="rval" style="color:{RED if j==i%4 else GRN}">{"KHATRA" if j==i%4 else "CHAL RAHA"}</span></div>'
            for j,n in enumerate(['GitLab server','ExifTool safai','Photo uploads','Office network'] if 'GITLAB' in cfg['topic'] else (['MCP server','AI agent','Wallet app','Clipboard'] if 'MCP' in cfg['topic'] else ['ASA firewall','FTD device','VPN gateway','Office network']))) + '</div>'
        B+=bars(i,accent)+btns('Haal check karo','Update plan banao',SKY,GRN)+'</div>'
    elif kind=='flow':
        url='network flow / hamla ka rasta'
        steps=['🌐 INTERNET','🔐 VPN GATE','👑 ROOT ACCESS','🏢 ANDAR NETWORK']
        B='<div class="main wide"><div class="flowcol">' + ''.join(
            f'<div class="fstep r{i}{" hotnode" if j==i%4 else ""}">{esc(st)}</div>' + ('<div class="fdown">⬇</div>' if j<3 else '')
            for j,st in enumerate(steps)) + '</div>'
        B+=rows([('Bina login rasta','BAND KARO',RED),('Gate par jaanch','ZARURI',GRN)],i,accent)+'</div>'
    elif kind=='accounts':
        url='admin / user accounts'
        B=side(['Users','Groups','Signup','Permissions'],0,accent)+'<div class="main">'
        B+=rows([('Purana / anjaan khaata','BAND KARO',RED),('Khula signup','BAND RAKHO',YEL),
                 ('Naya admin bana?','JAANCHO',RED),('Zimmedar banda','TAY KARO',GRN)],i,accent)
        B+=btns('Account list milao','Signup band karo',SKY,YEL)+bars(i,accent)+'</div>'
    elif kind=='checklist':
        url='aivi checklist / practical steps'
        items=['Version check karo','Backup pehle lo','Fixed release update','Logs jaancho','Password badlo','Phir test karo']
        B='<div class="main wide"><div class="ptitle">✅ Practical checklist</div>'
        B+=''.join(('<div class="capspace"></div>' if j==(3 if ORIENT=='landscape' else 2) else '')+f'<div class="row r{i}{" hot" if j==i%len(items) else ""}"><span class="rlab">{j+1}. {esc(t)}</span>'
                   f'<span class="rval" style="color:{GRN if j<i%len(items) else YEL}">{"✓ HO GAYA" if j<i%len(items) else "KARNA HAI"}</span></div>'
                   for j,t in enumerate(items))
        B+=btns('Aaj hi shuru karo','Har mahine dohrao',GRN,SKY)+'</div>'
    elif kind=='stat':
        url='report / bade number'
        B='<div class="main wide">'
        B+=f'<div class="bignum huge" style="color:{accent}">{esc(big or key)}</div><div class="bigsub">{esc(key.title())}</div>'
        B+=rows([('Search result pehle','JAAL',RED),('Repo live the','36',YEL),('Hataye gaye','17',GRN),('Kal phir aa sakte hain','SAVDHAAN',YEL)],i,accent)
        B+=bars(i,accent)+'</div>'
    elif kind=='endcard':
        url='aivi darknet / subscribe'
        B='<div class="main wide"><div class="endbox">'
        B+=f'<div class="endtitle">AIVI <span style="color:{RED}">DARKNET</span></div>'
        B+=f'<div class="bigsub">Roz aasan Hinglish mein cyber security</div>'
        B+=btns('▶ SUBSCRIBE karo','💬 Comment karo',RED,SKY)
        B+=rows([('Long video','MAIN CHANNEL',SKY),('Shorts','ETHICAL CHANNEL',GRN)],i,accent,spacer=0)
        B+='</div></div>'
    elif kind=='alert':
        url='security alert / warning'
        B='<div class="main wide"><div class="alertbox">'
        B+=f'<div class="alerttitle">⚠ DHYAAN DO!</div>'
        B+=rows([('Khatra asli hai','DHYAAN DO',RED),('Bina soche click mat karo','RUKO',YEL),
                 ('Pehle jaancho, phir bharosa','SAFE STEP',GRN)],i,accent,spacer=1)
        B+=btns('Ruko aur jaancho','Aage ka step dekho',RED,GRN)+'</div>'+bars(i,accent)+'</div>'
    else:  # dashboard
        url='aivi demo / system panel'
        words=[w for w in re.findall(r'[A-Za-z]{4,}',key)][:4] or ['System','Status']
        B=side(['Overview','Status','Action','Report'],i%4,accent)+'<div class="main">'
        B+=f'<div class="ptitle">{esc(key.title())}</div>'
        B+=rows([(w.title(),'CHECK KARO',YEL) for w in words]+[('Agla kadam','VIDEO MEIN AAGE',SKY)],i,accent)
        B+=bars(i,accent)+btns('Dhyaan se samjho','Practical step aage',SKY,GRN)+'</div>'
    return f'<div class="win v{v}" style="border-color:{accent}">{head(url,accent)}<div class="wbody">{B}</div><div class="scan scan{i}"></div></div>'

def classify(s, cfg):
    key, rom = s['key'], roman_of(s); txt=(key+' '+rom).lower()
    def has(*ws): return any(w in txt for w in ws)
    if has('comment','subscribe','aivi darknet','safe raho','gate mazboot','long video dekho'): return 'endcard'
    if has('clipboard','address','akshar','paste','copy kiya'): return 'address'
    if has('approval','ijaazat','permission','limited access','taakat','access do'): return 'approval'
    if has('malik check','malik dekho','owner','official','naam-star','star ka','repo ki umar','pehchaano','ajnabi'): return 'owner'
    if has('github','repo','search','clone','install code','helper tool','nakli mcp','mcp server','agent se juda','agent ke haath','pul','tool mila','naya tool','madadgaar','helper =','khatra pehle','daravni','pehle call','mcp =','file, data','computer par','asli khatra','naame'): return 'github'
    if has('wallet','dollar','payment','rakam','fund','test payment','49,900','bhaav'): return 'wallet'
    if has('code dekho','script','terminal','laal jhanda','test mahaul','asli chaabi nahi','sawaal poochho','clipboard kyun'): return 'code'
    if has('exif','metadata','chhupa code','safai','cve number','151084'): return 'exif'
    if has('photo','tasveer','upload'): return 'photo'
    if has('cvss','10/10','10.0','score','critical khami','critical,'): return 'gauge'
    if has('cve','advisory','cisa','kev','november','september','4 aur'): return 'advisory'
    if has('vpn','login','auth','ikev2','ssl'): return 'vpnlogin'
    if has('password','chaabi','key bhi','kunjiy'): return 'password'
    if has('log','naya admin','admin list','niyam','rules','kaun kab','record','anjaan login','badlav','gatividhi'): return 'logs'
    if has('account','khaata','signup','user','zimmedar','management'): return 'accounts'
    if has('version','update','patch','fix','release','backup','19.','13.68','theek kiya'): return 'update'
    if has('flow','step 1: internet','step 2','step 3','step 4','andar ka network','root access','root =','root code','bina login root'): return 'flow'
    if has('firewall','darwaza','gate','asa','ftd','device crash','crash','startup','andar kaun','ek device','peeche sab','ek firewall'): return 'firewall'
    if has('server','machine','device','gitlab.com','gitlab ki','kisko khatra'): return 'server'
    if has('checklist','practical','demo','ab karna','bachao pehle','startup ke liye','andar kaun','step','pehla kaam','doosra kaam','teesra','har mahine','aaj hi check','seekh','chhoti aadatein','sabase badi','samaay','samay tay','team ko batao','man lo','office mein'): return 'checklist'
    if re.search(r'\d',key): return 'stat'
    if has('khatra','hack','chor','warning','hamle','operation','february','ek din','sab normal','kal phir','beech ka dhokha','shak'): return 'alert'
    return 'dashboard'

# ---------- html ----------
def proj_dir(name):
    d=os.path.join(STUDIO,'scenes','fix-'+name)
    os.makedirs(os.path.join(d,'frames'),exist_ok=True)
    os.makedirs(os.path.join(d,'fonts'),exist_ok=True)
    src=os.path.join(STUDIO,'scenes',PROJECTS[name]['src'],'fonts')
    for f in os.listdir(src):
        dst=os.path.join(d,'fonts',f)
        if not os.path.exists(dst): shutil.copy(os.path.join(src,f),dst)
    for f in ['hyperframes.json','package.json']:
        dst=os.path.join(d,f)
        if not os.path.exists(dst): shutil.copy(os.path.join(STUDIO,'scenes',PROJECTS[name]['src'],f),dst)
    return d

def stage_html(name,cfg):
    d=proj_dir(name); src=os.path.join(STUDIO,'scenes',cfg['src'])
    scenes=json.load(open(os.path.join(src,'scenes.json')))
    t=json.load(open(os.path.join(src,'timings.json')))
    starts,ends,total=t['starts'],t['ends'],t['total']
    land=cfg['orient']=='landscape'; W,H=(1920,1080) if land else (1080,1920)
    kinds=[classify(s,cfg) for s in scenes]
    from collections import Counter; print(name,'kinds',Counter(kinds))
    html_scenes,anim=[],[]
    for i,(s,st,en) in enumerate(zip(scenes,starts,ends)):
        dur=en-st; key=s['key']
        if land:
            fs=int(min(92,1760/(max(len(key),1)*0.42))); title=esc(key)
        else:
            b1,b2=s.get('b1',key),s.get('b2','')
            fs=int(min(116,980/(max(len(b1),len(b2),1)*0.42)))
            title=esc(b1)+(f'<br><span class="t2">{esc(b2)}</span>' if b2 else '')
        caplen=len(re.sub(r'<[^>]+>','',s['cap']))
        cap_fs=(46 if caplen<=72 else 40) if land else (44 if caplen<=52 else 38)
        html_scenes.append(f'''
<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{dur:.2f}" data-track-index="0">
  <div class="title" id="ti{i+1}" style="font-size:{fs}px">{title}</div>
  <div class="winwrap" id="ww{i+1}">{mockup(kinds[i],s,i+1,cfg)}</div>
  <div class="caption"><span style="font-size:{cap_fs}px">{s['cap']}</span></div>
</section>''')
        anim.append(f'''
tl.fromTo("#sc{i+1}",{{opacity:.25,x:40}},{{opacity:1,x:0,duration:.35,ease:"power2.out"}},{max(0,st-0.1):.2f});
tl.fromTo("#ti{i+1}",{{y:-46,opacity:0,scale:.85}},{{y:0,opacity:1,scale:1,duration:.45,ease:"back.out(1.9)"}},{st+0.02:.2f});
tl.fromTo("#ww{i+1}",{{y:70,opacity:0,scale:.97}},{{y:0,opacity:1,scale:1,duration:.5,ease:"power3.out"}},{st+0.12:.2f});
tl.fromTo(".r{i+1}",{{x:-50,opacity:0}},{{x:0,opacity:1,duration:.35,stagger:.08,ease:"power2.out"}},{st+0.15:.2f});
tl.to("#ww{i+1}",{{y:-10,duration:1.3,yoyo:true,repeat:{max(2,int(dur/1.3))},ease:"sine.inOut"}},{st+0.8:.2f});
tl.fromTo(".scan{i+1}",{{top:"6%"}},{{top:"88%",duration:{max(1.6,dur-0.8):.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},{st+0.4:.2f});
tl.fromTo(".fill{i+1}",{{scaleX:.08}},{{scaleX:.92,duration:{max(1.2,dur-1.0):.2f},ease:"sine.inOut"}},{st+0.5:.2f});''')
        if i<len(scenes)-1:
            anim.append(f'tl.to("#sc{i+1}",{{opacity:0,x:-40,duration:.3,ease:"power2.in"}},{en+0.05:.2f});')
    layout = '''
.title{position:absolute;top:104px;left:60px;width:1800px;text-align:center;white-space:nowrap}
.winwrap{position:absolute;left:60px;top:222px;width:1800px;height:812px}
.caption{top:712px;padding:0 110px}
.side{width:270px}.main{flex:1}.row{font-size:34px;padding:13px 26px}.bars{height:42px}.btn{padding:19px 16px;font-size:34px}.sitem{padding:15px 24px}.ptitle{font-size:46px}
.bignum{font-size:170px}.bignum.huge{font-size:230px}.tline{font-size:37px}
.fnode{font-size:36px;padding:24px 30px}.fstep{font-size:42px;padding:20px}
.dropzone{padding:44px}.dzicon{font-size:110px}.endtitle{font-size:120px}''' if land else '''
.title{top:196px;left:40px;width:1000px;text-align:center;line-height:1.05}
.t2{color:#F87171}
.winwrap{left:36px;top:452px;width:1008px;height:1396px}
.caption{top:1268px;padding:0 36px}
.side{display:none}.main{flex:1}.row{font-size:37px;padding:21px 24px}.ptitle{font-size:48px}
.bignum{font-size:190px}.bignum.huge{font-size:210px}.tline{font-size:34px}
.fnode{font-size:30px;padding:20px 16px}.fstep{font-size:46px;padding:30px}
.dropzone{padding:42px}.dzicon{font-size:104px}.capspace{height:192px}.endtitle{font-size:104px}
.wbody{padding:30px}.field .fval{font-size:30px}'''
    doc=f'''<!doctype html>
<html lang="hi" data-resolution="{cfg['orient']}"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#020617;font-family:Sans,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;color:#F8FAFC;
background:radial-gradient(1200px 800px at 90% 0%,rgba(239,68,68,.38) 0%,rgba(2,6,23,0) 55%),
radial-gradient(1100px 900px at 0% 100%,rgba(37,99,235,.45) 0%,rgba(2,6,23,0) 55%),#020617}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:linear-gradient(90deg,#EF4444,#38BDF8);box-shadow:0 0 24px #EF4444;transform-origin:left;z-index:60}}
#badge{{position:absolute;top:40px;left:56px;z-index:60;font-family:SansB;font-size:38px;letter-spacing:2px;text-shadow:0 0 18px #38BDF8}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EF4444;box-shadow:0 0 18px #EF4444;margin-right:14px}}
#topic{{position:absolute;top:36px;right:56px;z-index:60;font-family:SansB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.6);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}}
.scene{{position:absolute;inset:0;opacity:0}}
.title{{position:absolute;font-family:Cond,sans-serif;color:#F8FAFC;letter-spacing:1px;
text-shadow:0 0 30px rgba(56,189,248,.75),0 0 64px rgba(239,68,68,.4);z-index:20}}
.winwrap{{position:absolute;z-index:10}}
.win{{position:relative;width:100%;height:100%;background:rgba(8,15,34,.96);border:4px solid #38BDF8;border-radius:36px;
box-shadow:0 0 60px rgba(37,99,235,.55),0 0 100px rgba(239,68,68,.28),inset 0 0 50px rgba(56,189,248,.10);overflow:hidden}}
.win.v1{{border-radius:20px}}.win.v2{{border-radius:48px}}
.whead{{display:flex;align-items:center;gap:13px;padding:20px 30px;border-bottom:3px solid rgba(56,189,248,.45);background:rgba(15,23,42,.9)}}
.dot{{width:24px;height:24px;border-radius:50%}}
.urlbar{{flex:1;font-family:SansB;font-size:31px;color:#7DD3FC;background:rgba(2,6,23,.85);border:2px solid rgba(56,189,248,.5);border-radius:999px;padding:10px 28px;white-space:nowrap;overflow:hidden}}
.live{{font-family:SansB;font-size:25px;color:#fff;border-radius:999px;padding:11px 24px;white-space:nowrap}}
.wbody{{display:flex;gap:34px;padding:36px;height:calc(100% - 92px)}}
.side{{display:flex;flex-direction:column;gap:16px}}
.sitem{{font-family:SansB;font-size:31px;color:#94A3B8;border:3px solid rgba(56,189,248,.3);border-radius:18px;padding:20px 24px;background:rgba(15,23,42,.8)}}
.sitem.on{{background:rgba(37,99,235,.35)}}
.main{{display:flex;flex-direction:column;gap:18px;min-width:0;height:100%}}
.main>*{{flex:none}}
.capspace{{height:138px;flex:none}}
.main.wide{{flex:1}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:24px;font-family:SansB;color:#E2E8F0;
background:rgba(15,23,42,.88);border:3px solid rgba(56,189,248,.35);border-radius:20px}}
.row.hot{{background:rgba(127,29,29,.45);box-shadow:0 0 34px rgba(239,68,68,.45)}}
.rval{{white-space:nowrap}}.mono{{font-family:monospace}}
.ptitle{{font-family:SansB;color:#F8FAFC;text-shadow:0 0 22px rgba(56,189,248,.7)}}
.searchbar{{font-family:SansB;font-size:38px;background:rgba(2,6,23,.9);border:3px solid #38BDF8;border-radius:999px;padding:22px 34px;display:flex;justify-content:space-between;align-items:center}}
.tag{{font-size:26px;color:#fff;border-radius:999px;padding:9px 22px;font-family:SansB;white-space:nowrap}}
.btnrow{{display:flex;gap:24px;margin-top:auto;padding-top:10px}}
.btn{{flex:1;text-align:center;font-family:SansB;font-size:37px;color:#fff;border-radius:999px;padding:24px 18px;box-shadow:0 0 36px rgba(239,68,68,.4)}}
.btn.ghost{{background:rgba(2,6,23,.7);border:3px solid}}
.bars{{display:flex;align-items:flex-end;gap:12px;height:150px;margin-top:auto;padding-top:16px}}
.bar{{flex:1;border-radius:10px 10px 0 0;opacity:.85}}
.field .flab{{font-family:SansB;font-size:32px;color:#94A3B8;margin-bottom:12px}}
.field .fval{{font-size:36px;color:#F8FAFC;background:rgba(2,6,23,.9);border:3px solid;border-radius:18px;padding:22px 28px;word-break:break-all}}
.swaparrow{{text-align:center;font-family:SansB;font-size:40px;color:#FDE047;text-shadow:0 0 24px rgba(253,224,71,.8)}}
.promptbox,.loginbox,.alertbox,.endbox{{display:flex;flex-direction:column;gap:22px;background:rgba(15,23,42,.75);border:3px dashed rgba(253,224,71,.6);border-radius:30px;padding:36px}}
.term{{background:#010409;border:3px solid rgba(56,189,248,.5);border-radius:24px;padding:34px;display:flex;flex-direction:column;gap:20px}}
.tline{{font-family:monospace;font-weight:bold}}
.bignum{{font-family:Cond,sans-serif;line-height:1;text-shadow:0 0 44px rgba(239,68,68,.65)}}
.bigsub{{font-family:SansB;font-size:40px;color:#CBD5E1}}
.gaugewrap{{display:flex;flex-direction:column;gap:16px;align-items:center;text-align:center}}
.gauge{{width:760px;max-width:92%}}
.progwrap{{height:36px;background:rgba(2,6,23,.9);border:3px solid rgba(56,189,248,.5);border-radius:999px;overflow:hidden}}
.progfill{{height:100%;transform-origin:left;border-radius:999px}}
.flowrow{{display:flex;align-items:center;gap:20px}}
.fnode{{flex:1;text-align:center;font-family:SansB;background:rgba(37,99,235,.3);border:3px solid #38BDF8;border-radius:24px;box-shadow:0 0 34px rgba(56,189,248,.5)}}
.hotnode{{background:rgba(220,38,38,.35)!important;border-color:#F87171!important;box-shadow:0 0 40px rgba(239,68,68,.65)!important}}
.farr{{font-size:52px;color:#FDE047}}
.flowcol{{display:flex;flex-direction:column;align-items:stretch;gap:8px}}
.fstep{{text-align:center;font-family:SansB;background:rgba(37,99,235,.3);border:3px solid #38BDF8;border-radius:24px}}
.fdown{{text-align:center;font-size:44px;color:#FDE047;line-height:1}}
.dropzone{{border:5px dashed #38BDF8;border-radius:32px;text-align:center;background:rgba(37,99,235,.16)}}
.dztext{{font-family:SansB;font-size:46px}}.dzsub{{font-size:33px;color:#94A3B8;margin-top:10px}}
.rack{{display:flex;flex-direction:column;gap:20px}}
.rackrow{{display:flex;align-items:center;gap:26px;font-family:SansB;font-size:38px;background:rgba(15,23,42,.9);border:3px solid rgba(56,189,248,.4);border-radius:20px;padding:26px 30px}}
.rackrow .rlab{{flex:1}}.led{{width:30px;height:30px;border-radius:50%;box-shadow:0 0 20px currentColor}}
.profrow{{display:flex;align-items:center;gap:28px}}
.avatar{{width:120px;height:120px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:SansB;font-size:64px;color:#fff}}
.pname{{font-family:SansB;font-size:48px}}.psub{{font-size:33px;color:#94A3B8;margin-top:8px}}
.alerttitle{{font-family:Cond,sans-serif;font-size:76px;color:#F87171;text-shadow:0 0 34px rgba(239,68,68,.7)}}
.endtitle{{font-family:Cond,sans-serif;text-shadow:0 0 40px rgba(56,189,248,.7)}}
.endbox{{align-items:center;text-align:center}}.endbox .btnrow,.endbox .row{{width:100%}}
.scan{{position:absolute;left:0;right:0;height:5px;background:linear-gradient(90deg,transparent,#38BDF8,#EF4444,transparent);opacity:.55;pointer-events:none}}
.caption{{position:absolute;left:0;right:0;text-align:center;z-index:40}}
.caption span{{display:inline-block;background:#020617;border:3px solid rgba(56,189,248,.65);color:#F8FAFC;
font-family:SansB;line-height:1.32;padding:18px 42px;border-radius:28px;max-width:{W-140}px;box-shadow:0 0 34px rgba(2,6,23,.8)}}
.caption b{{color:#FDE047}}
{layout}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{cfg['topic']}</div>
{''.join(html_scenes)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
{''.join(anim)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    open(os.path.join(d,'index.html'),'w').write(doc)
    json.dump(kinds,open(os.path.join(d,'kinds.json'),'w'))
    print(name,len(scenes),'scenes html total',total)

def stage_render(name,cfg):
    d=proj_dir(name)
    env=dict(os.environ,TMPDIR=os.path.join(STUDIO,'.tmp'),HYPERFRAMES_CACHE_DIR='/hf-cache-aivi')
    os.makedirs(env['TMPDIR'],exist_ok=True)
    if os.path.exists(os.path.join(d,'silent.mp4')): os.remove(os.path.join(d,'silent.mp4'))
    r=subprocess.run(['npx','-y','hyperframes@0.10.56','render','--fps','24','--workers','2','--output','silent.mp4'],
                     cwd=d,env=env,capture_output=True,text=True,timeout=7200)
    print(r.stdout[-1500:]); print(r.stderr[-1500:])
    if r.returncode!=0 or not os.path.exists(os.path.join(d,'silent.mp4')): raise SystemExit('render failed '+name)
    print(name,'render done',os.path.getsize(os.path.join(d,'silent.mp4')))

def stage_mix(name,cfg):
    d=proj_dir(name); src=os.path.join(STUDIO,'scenes',cfg['src'])
    t=json.load(open(os.path.join(src,'timings.json'))); starts,total=t['starts'],t['total']
    inputs=['-i',os.path.join(src,'audio','voice.mp3'),'-stream_loop','-1',
            '-i',os.path.join(STUDIO,'assets/music/soft-pad-calm.mp3')]
    filters=['[0:a]volume=1.0[voice]',
             f'[1:a]atrim=0:{total},volume=0.08,afade=t=in:d=2,afade=t=out:st={total-3}:d=3[music]']
    labels=['[voice]','[music]']; idx=2
    for i,st in enumerate(starts):
        if i>0:
            inputs+=['-i',os.path.join(STUDIO,'assets/sfx/whoosh.mp3')]
            filters.append(f'[{idx}:a]adelay={int(st*1000)}|{int(st*1000)},volume=0.30[w{i}]'); labels.append(f'[w{i}]'); idx+=1
        inputs+=['-i',os.path.join(STUDIO,'assets/sfx/pop.mp3')]
        pt=int((st+0.9)*1000)
        filters.append(f'[{idx}:a]adelay={pt}|{pt},volume=0.35[p{i}]'); labels.append(f'[p{i}]'); idx+=1
    filters.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.95[aout]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),
                    '-map','[aout]','-t',str(total),'-c:a','aac','-b:a','160k',
                    os.path.join(d,'final.m4a')],check=True)
    out=os.path.join(FILES,cfg['out']+'.mp4')
    if os.path.exists(out) and not os.path.exists(os.path.join(d,'old-rejected.mp4')):
        shutil.copy(out,os.path.join(d,'old-rejected.mp4'))
    subprocess.run(['ffmpeg','-y','-v','error','-i',os.path.join(d,'silent.mp4'),
                    '-i',os.path.join(d,'final.m4a'),'-map','0:v','-map','1:a',
                    '-c:v','copy','-c:a','copy','-shortest',out],check=True)
    print(name,'final',out,os.path.getsize(out))

def stage_frames(name,cfg):
    d=proj_dir(name); src=os.path.join(STUDIO,'scenes',cfg['src'])
    t=json.load(open(os.path.join(src,'timings.json'))); total=t['total']
    vid=os.path.join(FILES,cfg['out']+'.mp4')
    times=[3]+[int(x) for x in range(30,int(total),30)]+[int(total)-3]
    for sec in times:
        subprocess.run(['ffmpeg','-y','-v','error','-ss',str(sec),'-i',vid,'-frames:v','1',
                        '-vf','scale=480:-1',os.path.join(d,'frames',f'f{sec}.jpg')],check=True)
    cols=4; rows=(len(times)+cols-1)//cols
    subprocess.run(['ffmpeg','-y','-v','error','-i',vid,'-vf',f'fps=1/30,scale=480:-1,tile={cols}x{rows}',
                    '-frames:v','1',os.path.join(d,'frames','contact.jpg')],check=True)
    print(name,'frames',times)

STAGES=dict(html=stage_html,render=stage_render,mix=stage_mix,frames=stage_frames)
if __name__=='__main__':
    name,stage=sys.argv[1],sys.argv[2]; cfg=PROJECTS[name]
    if stage=='all':
        for st in ['html','render','mix','frames']:
            print('===',name,st,flush=True); STAGES[st](name,cfg)
    else: STAGES[stage](name,cfg)
