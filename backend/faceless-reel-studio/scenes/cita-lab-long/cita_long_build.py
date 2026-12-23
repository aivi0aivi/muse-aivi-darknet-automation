# -*- coding: utf-8 -*-
"""CITA Lab Fake Interview LONG (1920x1080, 62 scene) — Style 2 Dark Neon Terminal.
Reason: FBI / North-Korea-linked hacker group, malware code-test = technical/hacker content.
Voice 1 FINAL, never a footer, subtitle in the 65-72% band with the key word in yellow, every scene
one large full-frame animated visual related to the script key words (Redis demo level)."""
import os, re, json, html as H, subprocess, concurrent.futures

HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
GOALF = os.path.expanduser('~/workspace/goals/startups-ke-liye-cyber-security-business/files')
SCRIPT = os.path.join(GOALF, 'AIVI-Long-Script-CITA-Lab-Fake-Interview-2026-12-22.md')
VOICE = 'avocado_v2:vdc_31875_hi_in_0c994afa'
INK='#EAF6FF'; CY='#3DF2FF'; BL='#38BDF8'; RD='#FF2A3C'; PK='#FF5A6E'; YL='#FFE93C'; GN='#2EE66B'; AM='#FFB300'; PU='#B388FF'; DM='#8FB8D8'

def parse():
    txt = open(SCRIPT).read()
    scenes = []
    for m in re.finditer(r'### Scene (\d+)\nSentence: (.+)\nSubtitle: (.+)', txt):
        sub = m.group(3).strip()
        cap = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', H.escape(sub).replace('**','**'))
        # escape did not touch **; escape the sub above first, then apply bold
        cap = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', H.escape(sub))
        scenes.append(dict(n=int(m.group(1)), sentence=m.group(2).strip(),
                           subtitle=sub.replace('**',''), cap=cap))
    plan = open('VISUAL-PLAN.md').read()
    rows = re.findall(r'^\| (\d+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$', plan, re.M)
    assert len(scenes) == 62 and len(rows) == 62, (len(scenes), len(rows))
    for sc, r in zip(scenes, rows):
        assert sc['n'] == int(r[0])
        sc['title'] = r[1].strip(); sc['kind'] = 'cita-' + r[5].strip()
        sc['label'] = r[6].strip(); sc['visual'] = r[4].strip()
    json.dump(scenes, open('scenes.json','w'), ensure_ascii=False, indent=1)
    json.dump([s['kind'] for s in scenes], open('kinds.json','w'), indent=1)
    json.dump({'style':'dark-neon','reason':'FBI/North-Korea-linked hacker group, malware code-test — technical/hacker content'}, open('style.json','w'))
    print('parsed', len(scenes), 'scenes'); return scenes

def make_voice(scenes):
    os.makedirs('audio', exist_ok=True)
    def one(i):
        out = f'audio/s{i+1:02d}.mp3'
        if os.path.exists(out) and os.path.getsize(out) > 3000: return i, 'cached'
        r = subprocess.run(['/opt/hatch/bin/tts','speak','--voice',VOICE,'--language','hi',
                            '--speed','95','--output',os.path.abspath(out),'--text-stdin'],
                           input=scenes[i]['sentence'].encode(), capture_output=True, timeout=240)
        return i, 'ok' if r.returncode == 0 else 'FAIL ' + r.stderr.decode()[-200:]
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for i, st in ex.map(one, range(len(scenes))): print('voice', i+1, st, flush=True)
    durs = []
    for i in range(len(scenes)):
        r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',
                            f'audio/s{i+1:02d}.mp3'], capture_output=True, text=True)
        durs.append(float(r.stdout.strip()))
    starts = []; t = 0.0
    for d in durs: starts.append(round(t,2)); t += d + 1.15
    total = round(t + 0.5, 2)
    ends = [round(starts[i] + durs[i] + 1.15, 2) for i in range(len(durs))]; ends[-1] = total
    json.dump({'starts':starts,'ends':ends,'durs':durs,'total':total}, open('timings.json','w'))
    print('voice total', round(sum(durs),1), 'video total', total)
    return starts, ends, durs, total

CSS = """
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#02060F;font-family:Sans,sans-serif}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;color:#EAF6FF;background-color:#02060F;
background-image:radial-gradient(1300px 700px at 88% -10%,rgba(255,42,60,.34) 0%,rgba(2,6,15,0) 55%),
radial-gradient(1300px 760px at 4% 112%,rgba(0,160,255,.36) 0%,rgba(2,6,15,0) 55%),
linear-gradient(rgba(61,242,255,.055) 2px,transparent 2px),linear-gradient(90deg,rgba(61,242,255,.055) 2px,transparent 2px);
background-size:auto,auto,72px 72px,72px 72px}
#progress{position:absolute;top:0;left:0;height:10px;width:1920px;background:linear-gradient(90deg,#FF2A3C,#3DF2FF);box-shadow:0 0 20px rgba(61,242,255,.8);transform-origin:left;z-index:60}
#badge{position:absolute;top:34px;left:64px;z-index:60;font-family:SansB;font-size:40px;letter-spacing:3px;color:#FFFFFF;text-shadow:0 0 22px rgba(61,242,255,.9)}
#badge i{display:inline-block;width:24px;height:24px;border-radius:50%;background:#FF2A3C;box-shadow:0 0 18px #FF2A3C;margin-right:16px}
#topic{position:absolute;top:28px;right:64px;z-index:60;font-family:SansB;font-size:32px;color:#FFD7DB;background:rgba(90,0,12,.72);border:3px solid #FF2A3C;padding:12px 30px;border-radius:999px;box-shadow:0 0 26px rgba(255,42,60,.65)}
.scene{position:absolute;inset:0;z-index:5}
.title{position:absolute;top:112px;left:60px;width:1800px;font-family:Cond,sans-serif;color:#FFFFFF;letter-spacing:1px;text-align:center;line-height:1.02;text-shadow:0 0 34px rgba(61,242,255,.75),0 4px 0 rgba(255,42,60,.55);z-index:20}
.visual{position:absolute;top:248px;left:60px;width:1800px;height:438px;z-index:10}
.caption{position:absolute;top:714px;left:0;right:0;padding:0 120px;text-align:center;z-index:40}
.caption span{display:inline-block;background:rgba(2,10,24,.92);border:3px solid rgba(61,242,255,.85);color:#FFFFFF;font-family:SansB;line-height:1.3;padding:16px 44px;border-radius:26px;max-width:1620px;box-shadow:0 0 34px rgba(0,180,255,.45)}
.caption b{color:#FFE93C}
.abs{position:absolute}
.blob{border-radius:50%}
.card{background:rgba(3,18,36,.92);border:5px solid #3DF2FF;border-radius:30px;box-shadow:0 0 36px rgba(0,180,255,.45),inset 0 0 34px rgba(0,120,255,.18);text-align:center}
.ic{line-height:1.18;text-align:center;filter:drop-shadow(0 0 22px rgba(61,242,255,.55))}
.lb{font-family:SansB;text-align:center;line-height:1.18;color:#EAF6FF}
.sub{font-family:Sans;text-align:center;color:#8FB8D8;line-height:1.22}
.pill{border-radius:999px;padding:12px 30px;font-family:SansB;color:#FFFFFF;text-align:center;box-shadow:0 0 30px rgba(255,42,60,.55);line-height:1.15}
.bubble{background:rgba(3,18,36,.94);border:4px solid #3DF2FF;border-radius:28px;padding:20px 26px;font-family:SansB;line-height:1.25;color:#EAF6FF;box-shadow:0 0 30px rgba(0,180,255,.4)}
.phone{background:#0B1526;border:4px solid #1D4E79;border-radius:52px;padding:14px;box-shadow:0 0 40px rgba(0,140,255,.5)}
.screen{background:linear-gradient(180deg,#06233F,#020A18);border-radius:40px;width:100%;height:100%;position:relative;overflow:hidden}
.lap{background:#0B1526;border:4px solid #1D4E79;border-radius:26px;padding:14px;box-shadow:0 0 40px rgba(0,140,255,.5)}
.lapscreen{background:linear-gradient(180deg,#06233F,#020A18);border-radius:14px;width:100%;height:100%;position:relative;overflow:hidden}
.lapbase{background:#12314F;border-radius:0 0 20px 20px;box-shadow:0 0 24px rgba(0,140,255,.4)}
.paper{background:rgba(10,26,48,.95);border:4px solid #FFB300;border-radius:14px;box-shadow:0 0 28px rgba(255,179,0,.4)}
.paper i{display:block;height:12px;border-radius:6px;background:rgba(255,233,60,.75);margin:16px 18px}
.meter{height:62px;border:5px solid #3DF2FF;border-radius:999px;overflow:hidden;background:rgba(2,10,24,.9);box-shadow:0 0 26px rgba(0,180,255,.45)}
.mfill{height:100%;transform-origin:left center}
.line{height:9px;border-radius:5px;transform-origin:left center}
.dash{background:repeating-linear-gradient(90deg,#2EE66B 0 28px,transparent 28px 46px)}
.dashr{background:repeating-linear-gradient(90deg,#FF2A3C 0 28px,transparent 28px 46px)}
.dashc{background:repeating-linear-gradient(90deg,#3DF2FF 0 28px,transparent 28px 46px)}
.dot{border-radius:50%;box-shadow:0 0 24px rgba(255,42,60,.9)}
.ringc{border-radius:50%}
.cursor{clip-path:polygon(0 0,100% 62%,58% 68%,76% 100%,56% 100%,40% 72%,0 100%)}
.magring{border:14px solid #3DF2FF;border-radius:50%;background:rgba(61,242,255,.14);box-shadow:0 0 34px rgba(0,200,255,.7)}
.maghandle{background:#3DF2FF;border-radius:10px;transform:rotate(45deg);box-shadow:0 0 22px rgba(0,200,255,.8)}
.checkrow{display:flex;gap:22px;align-items:center;background:rgba(3,26,20,.92);border:4px solid #2EE66B;border-radius:24px;padding:18px 28px;box-shadow:0 0 28px rgba(46,230,107,.4)}
.tick{flex:0 0 62px;width:62px;height:62px;border-radius:50%;background:#2EE66B;color:#02140A;font-size:40px;text-align:center;line-height:62px;font-family:SansB}
.rowtx{font-family:SansB;line-height:1.2;color:#EAF6FF}
.door{background:linear-gradient(180deg,#0A2C4A,#02070F);border:6px solid #1D4E79;border-radius:20px 20px 6px 6px;transform-origin:left center;box-shadow:0 0 40px rgba(0,180,255,.5)}
.knob{position:absolute;right:22px;top:46%;width:30px;height:30px;border-radius:50%;background:#FFE93C;box-shadow:0 0 22px #FFE93C}
.term{background:rgba(2,8,20,.96);border:4px solid rgba(61,242,255,.7);border-radius:24px;padding:22px 30px;box-shadow:0 0 40px rgba(0,180,255,.5);overflow:hidden}
.term div{color:#7DD3FC;font-family:monospace;line-height:1.55;white-space:nowrap}
.term div b{color:#FFE93C}.term div .r{color:#FF5A6E}
.big{font-family:Cond,sans-serif;text-align:center;line-height:1.05;color:#FFF}
.flash{background:#FFFFFF;border-radius:24px}
.scanbar{height:24px;border-radius:12px;background:linear-gradient(90deg,transparent,#2EE66B,transparent);box-shadow:0 0 30px rgba(46,230,107,.85)}
.crossbar{height:32px;border-radius:16px;background:#FF2A3C;transform-origin:center;box-shadow:0 0 30px rgba(255,42,60,.8)}
.clockface{border-radius:50%;background:rgba(3,18,36,.94);border:10px solid #3DF2FF;box-shadow:0 0 38px rgba(0,200,255,.6)}
.hand{position:absolute;left:50%;bottom:50%;width:15px;margin-left:-7px;border-radius:8px;background:#FF2A3C;transform-origin:50% 100%;box-shadow:0 0 16px #FF2A3C}
.hand2{position:absolute;left:50%;bottom:50%;width:11px;margin-left:-5px;border-radius:6px;background:#EAF6FF;transform-origin:50% 100%}
.calhead{border-radius:24px 24px 0 0;color:#FFF;font-family:Cond;text-align:center}
.gridcell{border-radius:12px;border:3px solid rgba(255,179,0,.8);background:rgba(255,179,0,.10)}
.awning{background:repeating-linear-gradient(90deg,#FF2A3C 0 70px,#0A2C4A 70px 140px);border:5px solid #FF2A3C;border-radius:18px;box-shadow:0 0 30px rgba(255,42,60,.5)}
.counter{background:linear-gradient(180deg,#12314F,#071A30);border:4px solid #1D4E79;border-radius:18px;box-shadow:0 0 30px rgba(0,140,255,.45)}
.building{background:linear-gradient(180deg,rgba(10,44,74,.95),rgba(2,10,24,.97));border:5px solid #3DF2FF;border-radius:22px 22px 8px 8px;box-shadow:0 0 44px rgba(0,180,255,.55)}
.win{position:absolute;width:44px;height:34px;border-radius:6px;background:rgba(255,233,60,.9);box-shadow:0 0 16px rgba(255,233,60,.8)}
.vaultd{border-radius:50%;background:radial-gradient(circle at 50% 50%,#12314F 0 34%,#071A30 35% 62%,#0A2C4A 63%);border:9px solid #FFB300;box-shadow:0 0 48px rgba(255,179,0,.6)}
.netmesh{background:repeating-linear-gradient(45deg,rgba(255,42,60,.85) 0 5px,transparent 5px 34px),repeating-linear-gradient(-45deg,rgba(255,42,60,.85) 0 5px,transparent 5px 34px);border:4px solid #FF2A3C;border-radius:26px}
"""

def E(x,y,w,h,inner='',cls='',style='',anims=None,z=5):
    return dict(x=x,y=y,w=w,h=h,inner=inner,cls=cls,style=style,anims=anims or [],z=z)

def card(x,y,w,h,icon,label,sub='',color=CY,ics=120,lbs=40,anims=None,z=5,icon_style=''):
    inner=f'<div class="ic" style="font-size:{ics}px;width:{int(ics*1.18)}px;height:{int(ics*1.08)}px;margin:{max(6,(h-ics*1.12-lbs*1.35-42)//2)}px auto 0;{icon_style}">{icon}</div>'
    if label: inner+=f'<div class="lb" style="font-size:{lbs}px">{label}</div>'
    if sub: inner+=f'<div class="sub" style="font-size:29px;margin-top:5px">{sub}</div>'
    return E(x,y,w,h,inner,'card',f'border-color:{color}',anims,z)

def pill(x,y,w,text,bg=RD,fs=40,anims=None,z=8):
    return E(x,y,w,72,text,'pill',f'background:{bg};font-size:{fs}px',anims,z)

def emoji(x,y,w,size,glyph,anims=None,z=6,extra=''):
    return E(x,y,w,int(size*1.08),glyph,'ic',f'font-size:{size}px;{extra}',anims,z)

def phone(x,y,w,h,anims=None,z=3,head=''):
    inner='<div class="screen">'
    if head: inner+=f'<div style="position:absolute;top:0;left:0;right:0;height:70px;background:#0A4A7A;color:#FFF;font-family:SansB;font-size:33px;text-align:center;line-height:70px">{head}</div>'
    inner+='</div>'
    return E(x,y,w,h,inner,'phone','',anims,z)

def laptop(x,y,w,h,anims=None,z=3):
    return [E(x,y,w,h,'<div class="lapscreen"></div>','lap','',anims,z),
            E(x-34,y+h,w+68,32,'','lapbase','',anims,z)]

def bubble(x,y,w,text,fs=38,anims=None,z=7,border=CY):
    return E(x,y,w,116,text,'bubble',f'font-size:{fs}px;border-color:{border}',anims,z)

def term(x,y,w,h,lines,fs=34,anims=None,z=4):
    inner=''.join(f'<div style="font-size:{fs}px">{ln}</div>' for ln in lines)
    return E(x,y,w,h,inner,'term','',anims,z)

def meter(x,y,w,fill_pct,color,label):
    return [E(x,y,w,50,label,'lb',f'font-size:37px;text-align:left',[('slideL',0.35,{})],6),
            E(x,y+56,w,62,f'<div class="mfill" data-fill="{fill_pct}" style="width:100%;background:linear-gradient(90deg,{AM},{color})"></div>','meter','',[('pop',0.45,{})],6)]

def checklist(x,y,w,rows,delay0=0.55,color=GN):
    out=[]
    for i,r in enumerate(rows):
        out.append(E(x,y+i*116,w,100,f'<div class="tick">✓</div><div class="rowtx" style="font-size:37px">{r}</div>',
                     'checkrow',f'border-color:{color}',[('slideR',delay0+i*0.42,{}),('floaty',delay0+i*0.42+0.7,{'d':1.1+i*0.17,'y':7})],7))
    return out

def building(x,y,w,h,anims=None,z=3,lit=8):
    wins=''.join(f'<div class="win" style="left:{26+(j%4)*((w-90)//3)}px;top:{34+(j//4)*86}px;opacity:{1 if j<lit else .18}"></div>' for j in range(12))
    return E(x,y,w,h,wins,'building','',anims,z)

def calendar(x,y,w,h,month,mark,anims=None,color=RD):
    cells=''.join(f'<div class="gridcell" style="position:absolute;left:{30+(j%5)*((w-110)//4)}px;top:{128+(j//5)*74}px;width:58px;height:56px;{"background:#FFE93C;box-shadow:0 0 20px #FFE93C" if j==mark else ""}"></div>' for j in range(15))
    return E(x,y,w,h,f'<div class="calhead" style="background:{color};font-size:56px;padding:14px 0">{month}</div>'+cells,
             'card','overflow:hidden;padding:0',anims,5)

def backdrop(i):
    cols=['rgba(255,42,60,.16)','rgba(61,242,255,.15)','rgba(255,179,0,.13)','rgba(46,230,107,.12)','rgba(179,136,255,.14)','rgba(56,189,248,.15)']
    pos=[(120,-260),(1280,-280),(60,180),(1420,160),(760,-300),(420,220)]
    x,y=pos[i%6]
    return E(x,y,560,560,'','blob',f'background:{cols[i%6]}',[('floaty',0,{'d':2.6,'y':24})],1)

def dots(i):
    out=[]
    for j in range(6):
        x=(i*211+j*307)%1680+40; y=(i*97+j*71)%380+20
        out.append(E(x,y,18,18,'','dot',f'background:{[RD,CY,YL,GN,PK,BL][j%6]}',[('floaty',j*0.18,{'d':1.25+j*0.21,'y':28})],2))
    return out

# ---------------- 62 scene specs (visual 1800x438) ----------------
def scene_specs():
    S=[]
    # 1 fake office + interview table + vault opens
    S.append([building(60,10,430,330,[('slideL',0.08,{})],3,9),
        E(560,60,330,330,'','vaultd','',[('pop',0.35,{}),('spin',1.2,{'d':7.0})],4),
        emoji(655,140,150,130,'💰',[('pop',0.9,{}),('bounce',1.6,{'d':0.7,'y':24})],7),
        card(980,40,360,300,'💻','CODE TEST','interview table par',RD,150,44,[('slideR',0.3,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        emoji(1420,40,280,210,'🎭',[('pop',0.65,{}),('sway',1.5,{'d':0.9,'r':9})],7),
        E(520,352,760,9,'','line dashr','',[('draw',1.5,{})],4),
        E(525,338,36,36,'','dot',f'background:{RD}',[('travelX',1.7,{'dist':700,'d':1.8})],9),
        pill(1080,350,620,'⚠️ FAKE COMPANY, ASLI JAAL',RD,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 2 developer job board
    S.append([E(420,0,960,300,'','card','border-color:#38BDF8',[('rise',0.1,{})],3),
        bubble(480,36,380,'💼 Developer chahiye',38,[('pop',0.45,{}),('floaty',1.2,{'d':1.2,'y':9})]),
        bubble(920,36,380,'🚀 Remote job',38,[('pop',0.7,{}),('floaty',1.45,{'d':1.3,'y':9})]),
        bubble(700,170,400,'💰 Badi salary?',38,[('pop',0.95,{}),('pulse',1.7,{})],7,AM),
        emoji(90,90,300,240,'🧑‍💻',[('slideL',0.25,{}),('bounce',1.2,{'d':0.8,'y':20})],7),
        emoji(1430,90,300,240,'👩‍💻',[('slideR',0.4,{}),('bounce',1.35,{'d':0.85,'y':20})],7),
        pill(560,350,680,'har developer dhyaan de!',BL,40,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 3 FBI warning board + flicker sign
    S.append([card(120,20,520,320,'🚨','FBI WARNING','official chetaavni',RD,170,48,[('slideL',0.1,{}),('pulse',1.0,{})]),
        E(720,80,560,220,'NAKLI COMPANY','big','font-size:86px;color:#FF5A6E;text-shadow:0 0 34px #FF2A3C',[('pop',0.5,{}),('blink',1.4,{})],6),
        emoji(1360,60,340,260,'🏢',[('slideR',0.35,{}),('dim',1.8,{})],6),
        E(660,180,90,9,'','line dashr','',[('draw',1.2,{})],4),
        pill(560,350,680,'TraderTraitor group ka jaal',RD,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 4 CITA LAB sign peel, empty room
    S.append([E(430,30,940,240,'CITA LAB','big','font-size:210px;letter-spacing:14px;text-shadow:0 0 50px rgba(61,242,255,.95)',[('pop',0.15,{}),('floaty',1.0,{'d':1.5,'y':12})],6),
        E(430,30,940,240,'','flash','opacity:0',[('flash',1.5,{})],5),
        card(620,272,560,150,'🕳️','andar khaali kamra','',AM,80,38,[('rise',1.1,{}),('pulse',2.0,{})]),
        emoji(150,180,220,170,'🧪',[('pop',0.7,{}),('sway',1.5,{'d':0.9,'r':10})],7),
        emoji(1450,180,220,170,'❓',[('pop',0.9,{}),('bounce',1.7,{'d':0.7,'y':26})],7)])
    # 5 map dotted line server, question
    S.append([card(80,30,460,310,'🌍','map par link','report ke mutabik',BL,190,42,[('slideL',0.1,{}),('floaty',1.0,{'d':1.5,'y':12})]),
        E(560,180,640,9,'','line dashc','',[('draw',0.9,{})],4),
        E(565,166,36,36,'','dot',f'background:{CY}',[('travelX',1.1,{'dist':600,'d':1.7})],9),
        card(1240,30,460,310,'🖥️','anjaan server','',RD,190,44,[('slideR',0.35,{}),('pulse',1.3,{})]),
        emoji(820,20,170,140,'❓',[('drop',1.3,{}),('bounce',2.1,{'d':0.65,'y':28})],9),
        pill(560,350,680,'link bataya gaya hai, pakka nahi',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 6 calendar July circle + office light
    S.append([calendar(180,10,520,340,'JULY 2026',13,[('pop',0.15,{}),('flipX',1.2,{'d':2.4})]),
        E(500,240,150,150,'','ringc',f'border:11px solid {RD}',[('shrink',1.5,{'to':0.85,'d':1.8})],8),
        building(980,20,460,320,[('slideR',0.35,{})],3,11),
        emoji(1500,90,240,190,'💡',[('pop',0.9,{}),('pulse',1.6,{})],8),
        pill(560,360,680,'late July se active thi',RD,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 7 Singapore skyline pin mask
    S.append([building(120,90,340,250,[('rise',0.1,{})],3,7),
        building(500,30,380,310,[('rise',0.3,{})],3,10),
        building(920,110,320,230,[('rise',0.5,{})],3,6),
        emoji(1320,10,260,220,'📍',[('drop',0.8,{}),('bounce',1.7,{'d':0.7,'y':30})],9),
        card(1330,240,380,190,'🎭','pin ke andar mask','',RD,52,32,[('pop',1.4,{}),('floaty',2.2,{'d':1.2,'y':8})]),
        pill(300,350,640,'Singapore ka dawa tha',BL,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 8 April calendar stamp crack
    S.append([calendar(240,10,540,340,'APRIL 2026',4,[('slideL',0.1,{}),('flipY',1.3,{'d':2.4})],BL),
        emoji(920,20,320,220,'🗞️',[('pop',0.5,{}),('floaty',1.3,{'d':1.3,'y':13})],7),
        pill(860,350,500,'NAYI COMPANY?',AM,42,[('stamp',1.4,{'r':-9}),('pulse',2.2,{})]),
        E(300,300,420,10,'','line','background:#FF2A3C;transform:rotate(9deg);box-shadow:0 0 20px #FF2A3C',[('draw',1.9,{})],8),
        emoji(1420,90,260,210,'⚡',[('pop',1.1,{}),('shake',1.9,{})],8)])
    # 9 job cards web
    cards=[]
    for j,(ic,lb) in enumerate([('💼','JOB 1'),('🧑‍💻','DEV JOB'),('🌐','REMOTE'),('🚀','STARTUP')]):
        cards.append(card(90+j*440,40,380,270,ic,lb,'listing live', [CY,BL,PU,GN][j],130,42,
                          [('pop',0.25+j*0.28,{}),('floaty',1.1+j*0.28,{'d':1.2+j*0.15,'y':13})]))
    S.append(cards+[
        E(180,330,1440,9,'','line dashr','',[('draw',1.6,{})],4),
        E(190,316,36,36,'','dot',f'background:{RD}',[('travelX',1.8,{'dist':1380,'d':2.2})],9),
        pill(620,350,560,'🕸️ listing ka jaal',RD,40,[('stamp',2.2,{}),('pulse',2.9,{})])])
    # 10 recruiter mask terminal
    S.append([emoji(240,20,380,270,'🧑‍💼',[('slideL',0.1,{}),('floaty',1.0,{'d':1.4,'y':14})],6),
        emoji(600,10,240,190,'🎭',[('pop',0.8,{}),('travelXY',1.6,{'x':90,'y':90,'d':2.0})],9),
        term(980,30,700,310,['$ recruiter --profile','name: <b>hidden</b>','company: <span class="r">fake?</span>','> contact list loaded','> message bhejo...'],38,
             [('slideR',0.4,{}),('floaty',1.3,{'d':1.4,'y':10})]),
        pill(300,350,640,'recruiter ke bhesh mein',RD,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 11 DevOps rings server cloud vault
    S.append([emoji(740,30,320,240,'🧑‍💻',[('pop',0.15,{}),('bounce',1.0,{'d':0.85,'y':20})],7),
        E(640,10,520,340,'','ringc',f'border:10px dashed {CY}',[('spin',0.7,{'d':7.0})],4),
        card(90,60,380,270,'🖥️','SERVER','',BL,140,42,[('slideL',0.4,{}),('floaty',1.3,{'d':1.25,'y':12})]),
        card(1330,60,380,270,'☁️','CLOUD','',CY,140,42,[('slideR',0.6,{}),('floaty',1.5,{'d':1.35,'y':12})]),
        pill(560,350,680,'DevOps nishana kyun?',AM,42,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 12 key server doors
    doors=[]
    for j in range(4):
        doors.append(E(620+j*300,50,260,300,f'<div class="lb" style="font-size:64px;margin-top:36px">SRV {j+1}</div><div class="knob"></div>',
                       'door','',[('rise',0.15+j*0.22,{}),('doorOpen',1.0+j*0.5,{})],5))
    S.append([emoji(120,70,340,270,'🔑',[('slideL',0.1,{}),('sway',1.0,{'d':0.9,'r':12})],8)]+doors+
        [pill(560,350,680,'ek chaabi, kai darwaze',CY,42,[('stamp',2.4,{}),('pulse',3.1,{})])])
    # 13 red dot building network
    S.append([building(620,10,560,340,[('rise',0.1,{})],3,12),
        E(870,150,44,44,'','dot',f'background:{RD}',[('pop',0.7,{}),('pulse',1.4,{})],9),
        E(640,80,520,9,'','line dashr','transform:rotate(24deg)',[('draw',1.2,{})],8),
        E(640,290,520,9,'','line dashr','transform:rotate(-24deg)',[('draw',1.5,{})],8),
        card(90,70,400,270,'🧑','EK EMPLOYEE','',AM,140,40,[('slideL',0.35,{}),('floaty',1.2,{'d':1.3,'y':12})]),
        card(1310,70,400,270,'🏢','POORI COMPANY','',RD,140,38,[('slideR',0.55,{}),('shake',1.8,{})]),
        pill(560,350,680,'ek galti, bada nuksan',RD,42,[('stamp',2.1,{}),('pulse',2.8,{})])])
    # 14 interview table net laptop
    S.append([E(360,250,1080,60,'','counter','',[('rise',0.15,{})],4),
        emoji(420,40,300,240,'🧑‍💼',[('slideL',0.25,{}),('floaty',1.1,{'d':1.3,'y':12})],7),
        emoji(1080,40,300,240,'🧑‍💻',[('slideR',0.45,{}),('floaty',1.3,{'d':1.35,'y':12})],7),
        card(740,60,330,240,'💻','TEST LAPTOP','',RD,120,36,[('pop',0.8,{}),('pulse',1.6,{})]),
        E(660,20,500,330,'','netmesh','opacity:.85',[('shrink',1.4,{'to':0.9,'d':1.8})],8),
        pill(560,350,680,'jaal test mein chhupa tha',RD,40,[('stamp',2.1,{}),('pulse',2.8,{})])])
    # 15 code lines scroll red line
    S.append([term(180,10,1040,330,['function review(code) {','  const data = fetch(url);','  <span class="r">run(hiddenScript);</span>','  return result;','}','// code-review test'],33,
             [('slideL',0.1,{}),('floaty',1.0,{'d':1.5,'y':9})]),
        E(200,120,1000,26,'','scanbar','',[('scanY',0.8,{'dist':190,'d':1.7})],8),
        emoji(1350,40,300,220,'🔍',[('slideR',0.5,{}),('travelXY',1.4,{'x':-90,'y':70,'d':1.9})],8),
        pill(560,350,680,'ek line laal chamak rahi hai',RD,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 16 git server packet laptop
    S.append([card(90,50,420,290,'🖥️','GIT SERVER','anjaan wala',RD,150,42,[('slideL',0.1,{}),('pulse',1.1,{})]),
        E(540,190,700,9,'','line dashr','',[('draw',0.8,{})],4),
        emoji(560,110,170,140,'📦',[('pop',0.9,{}),('travelX',1.2,{'dist':620,'d':1.9})],9),
        card(1290,50,420,290,'💻','TUMHARA LAPTOP','',CY,150,38,[('slideR',0.35,{}),('floaty',1.2,{'d':1.3,'y':12})]),
        pill(500,350,800,'$ git clone — repo aa raha hai',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 17 run button shadow
    S.append([E(680,10,440,290,'▶ RUN','pill',f'background:{RD};font-size:104px;padding:78px 0;border-radius:60px',
                [('pop',0.2,{}),('grow',1.0,{'to':1.12,'d':1.8})],7),
        emoji(1180,50,320,240,'👤',[('slideR',0.7,{}),('sway',1.6,{'d':1.0,'r':8})],5,'opacity:.55'),
        emoji(240,60,300,220,'💻',[('slideL',0.4,{}),('floaty',1.2,{'d':1.3,'y':12})],6),
        pill(560,350,680,'code chalao? ruko, socho!',RD,42,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 18 laptop red spread
    S.append(laptop(520,30,760,300,[('rise',0.12,{})])+
        [E(600,80,600,200,'','blob','background:rgba(255,42,60,.5)',[('grow',0.8,{'to':1.35,'d':1.7})],6),
         emoji(820,90,180,150,'🦠',[('pop',1.0,{}),('shake',1.8,{})],8),
         emoji(180,80,300,240,'⚠️',[('slideL',0.5,{}),('pulse',1.4,{})],8),
         emoji(1340,80,300,240,'🚨',[('slideR',0.7,{}),('pulse',1.6,{})],8),
         pill(560,350,680,'repo chala, malware andar',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 19 keys tunnel
    S.append([card(90,60,400,280,'💻','LAPTOP','',CY,150,44,[('slideL',0.1,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        emoji(560,40,190,150,'🔑',[('pop',0.7,{}),('travelX',1.2,{'dist':480,'d':1.9})],9),
        emoji(560,212,190,128,'🗝️',[('pop',0.95,{}),('travelX',1.45,{'dist':460,'d':1.9})],9),
        E(1150,40,560,320,'','ringc','border:12px solid #FF2A3C;background:radial-gradient(circle,#000 0 55%,rgba(255,42,60,.25))',
          [('pop',0.5,{}),('shrink',1.4,{'to':0.92,'d':1.8})],5),
        pill(420,350,700,'credentials andhere tunnel mein',RD,38,[('stamp',2.1,{}),('pulse',2.8,{})])])
    # 20 keys vault lock
    S.append([emoji(120,30,210,160,'🔑',[('slideL',0.15,{}),('travelX',1.0,{'dist':380,'d':1.8})],8),
        emoji(130,212,210,128,'🗝️',[('slideL',0.4,{}),('travelX',1.25,{'dist':360,'d':1.8})],8),
        E(1050,10,480,340,'','vaultd','',[('slideR',0.3,{}),('spin',1.3,{'d':8.0})],5),
        emoji(1220,110,180,150,'🔐',[('pop',1.1,{}),('pulse',1.9,{})],8),
        E(420,190,600,9,'','line dashr','',[('draw',1.0,{})],4),
        pill(420,350,700,'chaabiyan crypto vault tak',AM,42,[('stamp',2.1,{}),('pulse',2.8,{})])])
    # 21 website layer empty office
    S.append([E(240,20,820,320,'','card','border-color:#3DF2FF;overflow:hidden;padding:0',[('slideL',0.1,{}),('floaty',1.0,{'d':1.4,'y':10})],5),
        E(240,20,820,74,'','awning','border-radius:24px 24px 0 0',[('pop',0.4,{})],6),
        bubble(320,130,560,'✨ chamakti website',44,[('pop',0.7,{}),('pulse',1.5,{})]),
        building(1180,60,420,280,[('slideR',0.5,{})],3,0),
        emoji(1400,90,220,180,'🕸️',[('pop',1.1,{}),('sway',1.9,{'d':0.9,'r':8})],8),
        pill(500,350,800,'asli jaisi, andar khaali',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 22 badge profile question stamp
    S.append([card(160,40,460,300,'🪪','CONFERENCE BADGE','',BL,150,38,[('slideL',0.15,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        card(1180,40,460,300,'👤','PROFILE CARD','',PU,150,42,[('slideR',0.4,{}),('floaty',1.3,{'d':1.35,'y':12})]),
        emoji(790,30,240,200,'❓',[('drop',0.9,{}),('bounce',1.8,{'d':0.65,'y':28})],9),
        pill(520,350,760,'profile = proof nahi hai',AM,42,[('stamp',1.9,{'r':-6}),('pulse',2.6,{})])])
    # 23 vault boundary line
    S.append([E(620,0,560,350,'','vaultd','',[('pop',0.15,{}),('spin',1.1,{'d':8.0})],5),
        emoji(830,110,170,140,'💵',[('pop',0.8,{}),('bounce',1.6,{'d':0.7,'y':24})],8),
        E(240,352,1320,12,'','line','background:#FFE93C;box-shadow:0 0 22px #FFE93C',[('draw',1.3,{})],8),
        pill(120,120,420,'hadd yahan hai',YL,40,[('stamp',1.7,{}),('pulse',2.4,{})],8),
        emoji(1330,90,300,240,'⚖️',[('slideR',0.6,{}),('sway',1.5,{'d':1.0,'r':7})],7)])
    # 24 newspaper headline engineer download
    S.append([E(160,10,900,330,'','paper','',[('slideL',0.1,{}),('flipY',1.4,{'d':2.6})],5),
        E(220,50,780,84,'BLOOMBERG REPORTING','lb','font-size:56px;color:#FFE93C',[('pop',0.5,{})],7),
        E(240,170,720,26,'','pill','background:rgba(61,242,255,.8);padding:0',[('draw',0.9,{})],7),
        E(240,230,560,26,'','pill','background:rgba(255,90,110,.85);padding:0',[('draw',1.15,{})],7),
        card(1180,40,460,300,'🧑‍💻','ENGINEER','fake interview mein',RD,140,42,[('slideR',0.45,{}),('floaty',1.3,{'d':1.3,'y':12})]),
        emoji(830,210,170,140,'⬇️',[('drop',1.2,{}),('bounce',2.0,{'d':0.6,'y':26})],9),
        pill(460,350,760,'malware download karwaya gaya',RD,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 25 October calendar dotted vault counter
    S.append([calendar(120,10,500,340,'OCT 2026',9,[('slideL',0.1,{}),('flipX',1.2,{'d':2.4})]),
        E(660,190,460,9,'','line dashr','',[('draw',0.9,{})],4),
        E(665,176,36,36,'','dot',f'background:{RD}',[('travelX',1.1,{'dist':420,'d':1.7})],9),
        E(1160,20,440,320,'','vaultd','',[('slideR',0.4,{}),('spin',1.3,{'d':8.0})],5),
        E(660,60,460,110,'$6.3 BILLION','big','font-size:82px;color:#FFE93C;text-shadow:0 0 34px rgba(255,233,60,.9)',
          [('pop',0.8,{}),('counter',1.2,{'from':0,'to':6,'suffix':'.3 BILLION'})],8),
        pill(560,350,680,'reported link, sawal ke saath',AM,38,[('stamp',2.1,{}),('pulse',2.8,{})])])
    # 26 newspaper vault no stamp
    S.append([E(520,0,760,300,'','paper','',[('rise',0.1,{}),('floaty',1.0,{'d':1.4,'y':11})],6),
        E(580,40,640,80,'YE REPORTING HAI','lb','font-size:58px;color:#FFE93C',[('pop',0.5,{})],7),
        E(600,150,600,26,'','pill','background:rgba(61,242,255,.8);padding:0',[('draw',0.9,{})],7),
        E(600,210,440,26,'','pill','background:rgba(255,90,110,.85);padding:0',[('draw',1.15,{})],7),
        emoji(200,70,270,200,'🏦',[('slideL',0.45,{}),('pulse',1.4,{})],6),
        emoji(1370,70,270,200,'🚫',[('slideR',0.65,{}),('shake',1.7,{})],8),
        pill(500,350,800,'pakke saboot wala stamp nahi',AM,40,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 27 map denied board
    S.append([card(120,40,500,300,'🌍','MAP','',BL,170,46,[('slideL',0.1,{}),('floaty',1.1,{'d':1.4,'y':12})]),
        E(760,60,620,240,'DENIED','big','font-size:150px;color:#FF5A6E;text-shadow:0 0 44px #FF2A3C;border:8px solid #FF2A3C;border-radius:28px;padding-top:26px;background:rgba(90,0,12,.55)',
          [('stamp',0.8,{'r':-5}),('pulse',1.7,{})],7),
        emoji(1440,70,260,210,'❓',[('pop',1.2,{}),('bounce',2.0,{'d':0.65,'y':26})],8),
        pill(500,350,800,'inkaar bhi record par hai',AM,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 28 office lights off
    S.append([building(560,10,680,340,[('rise',0.1,{})],3,12),
        E(560,10,680,340,'','flash','background:#02060F;opacity:0',[('dim',1.6,{})],6),
        emoji(220,60,270,200,'🔌',[('slideL',0.5,{}),('travelXY',1.4,{'x':-50,'y':40,'d':1.8})],8),
        emoji(1350,60,270,200,'🌑',[('slideR',0.7,{}),('pulse',1.6,{})],8),
        pill(500,350,800,'October 2026 tak offline',BL,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 29 sign new name web
    S.append([E(420,40,960,220,'','card','border-color:#FFB300',[('rise',0.1,{})],4),
        E(470,90,860,120,'NAYA NAAM ???','big','font-size:104px;color:#FFE93C;text-shadow:0 0 36px rgba(255,179,0,.9)',
          [('pop',0.6,{}),('blink',1.6,{})],7),
        E(560,270,680,150,'','netmesh','opacity:.8',[('grow',1.2,{'to':1.08,'d':1.8})],6),
        emoji(150,90,260,210,'🎭',[('slideL',0.5,{}),('sway',1.4,{'d':0.9,'r':9})],8),
        emoji(1400,90,260,210,'🕸️',[('slideR',0.7,{}),('pulse',1.6,{})],8),
        pill(500,350,800,'naam badla, jaal wahi',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 30 split screen line
    S.append([card(120,40,680,300,'🏢','CITA LAB','ye kahani',CY,150,48,[('slideL',0.15,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        card(1000,40,680,300,'❔','DOOSRI BAAT','alag se',PU,150,46,[('slideR',0.4,{}),('floaty',1.3,{'d':1.35,'y':12})]),
        E(894,20,12,340,'','line','background:#FFE93C;box-shadow:0 0 24px #FFE93C;transform-origin:top',[('drawY',0.9,{})],8),
        pill(560,350,680,'do hisse, saaf alag',YL,42,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 31 contagious interview different table
    S.append([E(300,250,1200,60,'','counter','',[('rise',0.15,{})],4),
        emoji(400,50,260,200,'🧑‍💼',[('slideL',0.3,{}),('floaty',1.2,{'d':1.3,'y':12})],7),
        emoji(1140,50,260,200,'🧑‍💻',[('slideR',0.5,{}),('floaty',1.4,{'d':1.35,'y':12})],7),
        E(700,40,400,140,'CONTAGIOUS','big','font-size:78px;color:#B388FF;text-shadow:0 0 36px rgba(179,136,255,.9)',
          [('pop',0.8,{}),('pulse',1.7,{})],8),
        pill(500,350,800,'alag campaign, alag naam',PU,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 32 git status terminal meter
    S.append([term(120,20,900,320,['$ <b>git status</b>','On branch main','nothing to commit','<span class="r">?? hidden-file</span>','&gt; sirf padhne wala command'],34,
             [('slideL',0.1,{}),('floaty',1.0,{'d':1.4,'y':9})])]+
        meter(1120,90,560,0.5,AM,'moderate confidence')+
        [emoji(1380,205,200,150,'🦠',[('pop',1.2,{}),('shake',2.0,{})],8),
         pill(300,350,700,'git status bhi? hadd ke saath',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 33 do board apart
    S.append([card(180,50,560,290,'🏢','CITA LAB','',CY,150,50,[('slideL',0.2,{}),('travelX',1.4,{'dist':-70,'d':1.9})]),
        card(1060,50,560,290,'🎭','CONTAGIOUS','',PU,150,46,[('slideR',0.45,{}),('travelX',1.6,{'dist':70,'d':1.9})]),
        emoji(820,80,170,140,'↔️',[('pop',1.0,{}),('pulse',1.8,{})],8),
        pill(560,350,680,'dono alag hain, ek mat samjho',YL,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 34 folder warning tag
    S.append([card(560,20,680,320,'📁','CODE FOLDER','interview wala',AM,150,46,[('pop',0.15,{}),('floaty',1.0,{'d':1.35,'y':12})]),
        pill(1080,40,520,'⚠️ ANJAAN FILE',YL,44,[('stamp',1.1,{'r':8}),('pulse',1.9,{})]),
        emoji(220,80,280,220,'❓',[('slideL',0.5,{}),('bounce',1.4,{'d':0.7,'y':24})],8),
        pill(500,350,800,'code = anjaan file maano',AM,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 35 checklist board protection
    S.append([E(420,0,960,340,'','card','border-color:#2EE66B',[('rise',0.1,{})],3)]+
        checklist(520,36,760,['company jaancho','code alag rakho','shak ho toh ruko'],0.55)+
        [emoji(140,80,260,210,'🛡️',[('slideL',0.5,{}),('pulse',1.4,{})],8),
         emoji(1430,80,260,210,'✅',[('slideR',0.7,{}),('bounce',1.6,{'d':0.7,'y':24})],8)])
    # 36 domain magnifier
    S.append([E(240,90,1320,150,'company-name.com','big','font-size:118px;color:#3DF2FF;text-shadow:0 0 38px rgba(61,242,255,.9);font-family:monospace',
                [('pop',0.15,{}),('floaty',1.0,{'d':1.4,'y':10})],6),
        E(360,40,240,240,'','magring','',[('travelX',1.0,{'dist':900,'d':2.2})],8),
        E(560,250,36,150,'','maghandle','',[('travelX',1.0,{'dist':900,'d':2.2})],8),
        pill(560,350,680,'domain akshar-akshar jaancho',CY,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 37 recruiter card official door
    S.append([card(100,50,460,290,'🧑‍💼','RECRUITER','',AM,150,46,[('slideL',0.15,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        E(590,190,560,9,'','line dash','',[('draw',0.9,{})],4),
        E(595,176,36,36,'','dot',f'background:{GN}',[('travelX',1.1,{'dist':520,'d':1.7})],9),
        E(1180,30,440,320,'<div class="lb" style="font-size:52px;margin-top:44px">OFFICIAL<br/>WEBSITE</div><div class="knob"></div>',
          'door','',[('rise',0.4,{}),('doorOpen',1.5,{})],5),
        pill(500,350,800,'official channel se verify karo',GN,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 38 given number aside, official search
    S.append([card(120,50,500,290,'📱','DIYA NUMBER','saamne wale ka',RD,150,42,[('slideL',0.15,{}),('dim',1.5,{})]),
        emoji(740,60,240,180,'🔍',[('pop',0.7,{}),('travelXY',1.4,{'x':90,'y':40,'d':1.9})],8),
        card(1120,50,500,290,'🏢','OFFICIAL NUMBER','khud dhoondho',GN,150,40,[('slideR',0.45,{}),('pulse',1.5,{})]),
        pill(500,350,800,'diya number = saboot nahi',AM,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 39 pause phone official
    S.append([E(320,20,320,290,'⏸','pill',f'background:{AM};font-size:180px;padding:42px 0;border-radius:50%',
                [('pop',0.2,{}),('pulse',1.1,{})],7),
        phone(900,10,340,350,[('slideR',0.45,{}),('sway',1.4,{'d':0.9,'r':6})],5,'OFFICIAL'),
        emoji(1330,90,300,240,'📞',[('pop',0.9,{}),('ring',1.7,{})],8),
        pill(500,350,800,'shak ho toh test roko, confirm karo',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 40 work laptop safe ring, code outside
    S.append(laptop(620,50,560,260,[('rise',0.12,{})])+
        [E(560,10,680,340,'','ringc',f'border:11px dashed {GN}',[('spin',0.7,{'d':7.0})],6),
         card(90,70,400,270,'📁','TEST CODE','bahar ruko',RD,140,42,[('slideL',0.45,{}),('shake',1.6,{})]),
         emoji(1360,80,300,240,'🔒',[('slideR',0.65,{}),('pulse',1.5,{})],8),
         pill(500,350,800,'work laptop par code bilkul nahi',GN,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 41 VM room
    S.append([E(460,0,880,350,'','card','border-color:#B388FF;background:rgba(30,10,60,.55)',[('rise',0.1,{})],3),
        E(520,26,760,70,'VIRTUAL MACHINE','lb','font-size:52px;color:#B388FF',[('pop',0.45,{})],7)]+
        laptop(720,120,380,180,[('pop',0.7,{}),('floaty',1.5,{'d':1.3,'y':10})],6)+
        [emoji(150,80,280,220,'🧱',[('slideL',0.5,{}),('pulse',1.4,{})],7),
         emoji(1390,80,280,220,'🧱',[('slideR',0.7,{}),('pulse',1.6,{})],7),
         pill(560,350,680,'alag test machine ya VM',PU,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 42 keys files locker
    S.append([card(100,50,460,290,'💻','TEST MACHINE','khaali rakho',PU,150,40,[('slideL',0.15,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        emoji(620,35,190,150,'🔑',[('pop',0.7,{}),('travelX',1.2,{'dist':460,'d':1.8})],9),
        emoji(620,198,190,138,'📁',[('pop',0.95,{}),('travelX',1.45,{'dist':440,'d':1.8})],9),
        card(1240,50,460,290,'🗄️','ALAG LOCKER','accounts yahan',GN,150,40,[('slideR',0.4,{}),('pulse',1.5,{})]),
        pill(460,350,880,'passwords aur personal files bahar',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 43 folder files run locked
    S.append([card(180,30,560,320,'📂','REPO FILES','sirf dekho',CY,170,46,[('slideL',0.15,{}),('floaty',1.1,{'d':1.3,'y':12})]),
        E(820,70,300,26,'','pill','background:rgba(61,242,255,.8);padding:0',[('draw',0.7,{})],7),
        E(820,140,240,26,'','pill','background:rgba(255,233,60,.85);padding:0',[('draw',0.95,{})],7),
        E(820,210,280,26,'','pill','background:rgba(255,90,110,.85);padding:0',[('draw',1.2,{})],7),
        E(1200,50,380,230,'▶ RUN','pill',f'background:#334155;font-size:76px;padding:70px 0;border-radius:44px',
          [('pop',0.8,{}),('dim',1.6,{})],7),
        emoji(1400,288,180,118,'🔒',[('stamp',1.5,{}),('pulse',2.2,{})],9),
        pill(420,350,760,'pehle dekho, chalao nahi',CY,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 44 clock stop sign
    S.append([E(240,10,340,340,'<div class="hand" style="height:130px"></div><div class="hand2" style="height:95px"></div>',
                'clockface','',[('pop',0.15,{}),('handSpin',0.8,{})],6),
        card(720,50,460,290,'📄','AJEEB SCRIPT','chhupi file?',RD,150,40,[('pop',0.5,{}),('shake',1.6,{})]),
        emoji(1320,30,300,230,'🛑',[('stamp',1.1,{}),('pulse',1.9,{})],8),
        pill(500,350,800,'jaldbaazi ka dabav = ruko',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 45 candidate question answer board
    S.append([emoji(220,40,320,240,'🧑‍💻',[('slideL',0.15,{}),('bounce',1.1,{'d':0.8,'y':20})],7),
        bubble(580,50,560,'Security sawal hai 🙋',46,[('pop',0.7,{}),('floaty',1.5,{'d':1.2,'y':10})]),
        card(1240,50,460,290,'🏢','ASLI COMPANY','shant jawab degi',GN,140,40,[('slideR',0.5,{}),('pulse',1.5,{})]),
        E(600,250,560,9,'','line dash','',[('draw',1.3,{})],4),
        E(605,236,36,36,'','dot',f'background:{GN}',[('travelX',1.5,{'dist':520,'d':1.7})],9),
        pill(500,350,800,'sawal puchho, daro mat',GN,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 46 startup rule board room
    S.append([E(160,10,760,340,'','card','border-color:#2EE66B',[('slideL',0.1,{})],4),
        E(220,40,640,80,'STARTUP RULE','lb','font-size:64px;color:#2EE66B',[('pop',0.45,{})],7)]+
        checklist(240,140,600,['bahari code alag','environment mein hi'],0.8)+
        [E(1080,40,560,300,'','card','border-color:#B388FF;background:rgba(30,10,60,.55)',[('slideR',0.5,{})],4),
         emoji(1260,80,240,180,'💻',[('pop',0.95,{}),('floaty',1.7,{'d':1.3,'y':12})],7),
         pill(500,350,800,'rule board par likh do',GN,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 47 key split people
    S.append([emoji(790,0,240,180,'🔑',[('pop',0.15,{}),('sway',1.0,{'d':0.9,'r':10})],8),
        E(300,240,1200,9,'','line dashc','',[('draw',0.9,{})],4)]+
        [card(120+j*440,250,360,180,'🧑',f'PERSON {j+1}','', [CY,GN,AM,PU][j],84,36,
              [('pop',0.7+j*0.3,{}),('floaty',1.5+j*0.3,{'d':1.2,'y':9})]) for j in range(4)])
    # 48 laptop warning recovery path
    S.append(laptop(620,40,560,270,[('rise',0.12,{})])+
        [emoji(820,80,190,160,'🚨',[('pop',0.7,{}),('pulse',1.4,{})],8),
         E(180,320,1440,10,'','line dash','',[('draw',1.3,{})],6),
         E(190,306,38,38,'','dot',f'background:{GN}',[('travelX',1.5,{'dist':1400,'d':2.2})],9),
         pill(120,120,420,'galti ho gayi?',RD,44,[('stamp',1.0,{}),('pulse',1.8,{})]),
         pill(1280,120,420,'recovery raasta →',GN,40,[('stamp',1.7,{}),('pulse',2.4,{})])])
    # 49 wifi cut
    S.append([emoji(740,10,340,260,'📶',[('pop',0.15,{}),('pulse',1.0,{})],7),
        E(620,150,580,34,'','crossbar','transform:rotate(24deg)',[('drawC',1.1,{})],9),
        E(620,150,580,34,'','crossbar','transform:rotate(-24deg)',[('drawC',1.4,{})],9),
        card(120,70,400,270,'💻','MACHINE','akeli karo',CY,140,42,[('slideL',0.45,{}),('floaty',1.3,{'d':1.3,'y':12})]),
        emoji(1320,80,300,240,'🔌',[('slideR',0.65,{}),('travelXY',1.5,{'x':80,'y':70,'d':1.8})],8),
        pill(560,350,680,'sabse pehle net band',RD,44,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 50 hand away clean device
    S.append([card(100,50,460,290,'💻','USI MACHINE','password nahi',RD,150,40,[('slideL',0.15,{}),('dim',1.5,{})]),
        emoji(620,70,240,190,'✋',[('pop',0.7,{}),('travelX',1.3,{'dist':300,'d':1.8})],9),
        phone(1240,10,340,350,[('slideR',0.45,{}),('pulse',1.5,{})],5,'SAAF DEVICE'),
        pill(500,350,800,'usi machine se password nahi',AM,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 51 clean phone new key sessions off
    S.append([phone(240,10,340,350,[('slideL',0.15,{})],5,'SAAF DEVICE'),
        emoji(720,50,260,200,'🔑',[('pop',0.6,{}),('spin',1.4,{'d':2.8})],8),
        card(1120,50,520,290,'🚪','PURANE SESSION','sab band karo',GN,150,40,[('slideR',0.5,{}),('pulse',1.5,{})]),
        E(1030,180,80,9,'','line dash','',[('draw',1.2,{})],4),
        pill(500,350,800,'nayi chaabi, purane session band',GN,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 52 alarm team board
    S.append([emoji(200,40,320,240,'🔔',[('slideL',0.15,{}),('ring',1.0,{})],8),
        E(580,190,560,9,'','line dashr','',[('draw',0.9,{})],4),
        E(585,176,36,36,'','dot',f'background:{RD}',[('travelX',1.1,{'dist':520,'d':1.6})],9),
        card(1180,40,520,300,'🛡️','SECURITY TEAM','turant batao',GN,150,42,[('slideR',0.45,{}),('pulse',1.5,{})]),
        pill(500,350,800,'IT team ko turant khabar',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 53 dark path light band
    S.append([E(200,240,1400,90,'','counter','background:linear-gradient(90deg,#1A0508,#FF2A3C)',[('slideL',0.15,{}),('grow',1.0,{'to':1.04,'d':1.8})],4),
        emoji(760,20,320,250,'💡',[('drop',0.8,{}),('pulse',1.7,{})],8),
        E(880,270,40,40,'','dot',f'background:{YL}',[('pop',1.4,{}),('pulse',2.1,{})],9),
        pill(140,110,460,'chhipaya = nuksan bada',RD,38,[('stamp',1.0,{}),('pulse',1.8,{})]),
        pill(1220,110,460,'jaldi bataya = raasta band',GN,36,[('stamp',1.7,{}),('pulse',2.4,{})])])
    # 54 account cards list
    S.append([E(520,0,760,350,'','card','border-color:#3DF2FF',[('rise',0.1,{})],3)]+
        checklist(600,30,600,['email account','cloud account','code account'],0.55,color=CY)+
        [emoji(160,80,280,220,'👤',[('slideL',0.5,{}),('bounce',1.4,{'d':0.8,'y':20})],7),
         emoji(1380,80,280,220,'📋',[('slideR',0.7,{}),('floaty',1.6,{'d':1.3,'y':12})],7)])
    # 55 vault alarm team line
    S.append([E(180,20,460,320,'','vaultd','',[('slideL',0.15,{}),('spin',1.2,{'d':8.0})],5),
        emoji(350,110,170,140,'💰',[('pop',0.8,{}),('bounce',1.6,{'d':0.7,'y':22})],8),
        emoji(780,50,260,200,'🚨',[('pop',0.9,{}),('pulse',1.7,{})],8),
        E(1060,190,220,9,'','line dashr','',[('draw',1.3,{})],4),
        card(1300,60,420,280,'👥','PAISE WALI TEAM','turant khabar',AM,140,36,[('slideR',0.55,{}),('pulse',1.6,{})]),
        pill(500,350,800,'crypto pahunch ho toh turant bolo',AM,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 56 laptop check tag door band
    S.append(laptop(420,50,600,270,[('rise',0.12,{})])+
        [pill(800,24,440,'🔍 EXPERT JAANCH',AM,42,[('stamp',1.0,{'r':7}),('pulse',1.8,{})]),
         E(1260,40,380,310,'<div class="lb" style="font-size:52px;margin-top:50px">KAAM<br/>BAND</div><div class="knob"></div>',
           'door','',[('rise',0.5,{}),('dim',1.6,{})],5),
         emoji(140,90,260,210,'⛔',[('slideL',0.6,{}),('pulse',1.5,{})],8),
         pill(420,350,760,'jaanch ke bina wapas nahi',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 57 scenes line join
    icons=['🏢','💻','🦠','🔑','🛡️']
    S.append([E(160,210,1480,10,'','line dashc','',[('draw',0.7,{})],4)]+
        [card(90+j*350,40,300,260,ic,'','', [CY,BL,RD,AM,GN][j],150,40,
              [('pop',0.4+j*0.32,{}),('floaty',1.3+j*0.32,{'d':1.2,'y':13})]) for j,ic in enumerate(icons)]+
        [E(170,196,38,38,'','dot',f'background:{CY}',[('travelX',1.2,{'dist':1440,'d':2.4})],9),
         pill(560,330,680,'poori kahani, ek line',CY,42,[('stamp',2.2,{}),('pulse',2.9,{})])])
    # 58 job board hand key stops
    S.append([building(120,30,520,310,[('slideL',0.1,{})],3,10),
        bubble(180,50,400,'💼 Badi naukri!',44,[('pop',0.6,{}),('pulse',1.4,{})]),
        emoji(780,30,300,220,'✋',[('pop',0.9,{}),('sway',1.7,{'d':0.8,'r':10})],9),
        emoji(1200,50,260,200,'🔑',[('slideR',0.6,{}),('dim',1.7,{})],7),
        E(1100,60,34,300,'','crossbar','transform:rotate(0deg);width:34px;height:300px',[('drawY',1.3,{})],8),
        pill(500,350,800,'system ki chaabi mat do',RD,44,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 59 three step
    steps=[('🔍','JAANCHO',CY),('💻','ALAG MACHINE',PU),('🛑','RUKO',RD)]
    S.append([card(90+j*590,50,520,280,ic,lb,'',col,150,46,
                   [('pop',0.35+j*0.55,{}),('floaty',1.3+j*0.55,{'d':1.25,'y':13})]) for j,(ic,lb,col) in enumerate(steps)]+
        [emoji(592,130,76,72,'➜',[('pop',1.0,{}),('travelX',1.5,{'dist':8,'d':0.9})],9),
         emoji(1182,130,76,72,'➜',[('pop',1.5,{}),('travelX',2.0,{'dist':8,'d':0.9})],9),
         pill(500,350,800,'jaancho, alag rakho, ruko',GN,44,[('stamp',2.3,{}),('pulse',3.0,{})])])
    # 60 phone friends message
    S.append([phone(180,10,340,350,[('slideL',0.15,{})],5,'SHARE KARO')]+
        [card(700+(j%2)*520,30+(j//2)*190,460,170,'🧑‍💻',f'DOST {j+1}','', [CY,GN,AM,PU][j],80,36,
              [('pop',0.6+j*0.35,{}),('floaty',1.4+j*0.35,{'d':1.2,'y':9})]) for j in range(4)]+
        [E(540,190,150,9,'','line dash','',[('draw',1.0,{})],4),
         E(545,176,36,36,'','dot',f'background:{GN}',[('travelX',1.2,{'dist':130,'d':1.2})],9)])
    # 61 AIVI board learners
    S.append([E(360,10,1080,165,'AIVI DARKNET','big','font-size:140px;letter-spacing:8px;text-shadow:0 0 48px rgba(255,42,60,.95)',
                [('pop',0.15,{}),('pulse',1.1,{})],7)]+
        [emoji(280+j*330,215,220,120,g,[('pop',0.6+j*0.3,{}),('bounce',1.4+j*0.3,{'d':0.75,'y':20})],7)
         for j,g in enumerate(['🧑‍💻','👩‍💻','🧑','👨‍💻'])]+
        [pill(560,350,680,'seekhne ke liye judiye',RD,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 62 ring board alert
    S.append([E(640,0,520,350,'','ringc',f'border:12px dashed {GN}',[('spin',0.6,{'d':7.0})],5),
        emoji(800,40,220,160,'🛡️',[('pop',0.5,{}),('pulse',1.4,{})],8),
        E(660,250,480,90,'AIVI DARKNET','lb','font-size:56px;text-shadow:0 0 30px rgba(61,242,255,.9)',
          [('pop',1.0,{}),('floaty',1.8,{'d':1.3,'y':9})],8),
        emoji(240,90,280,220,'⭐',[('slideL',0.6,{}),('travelY',1.5,{'dist':-70,'d':1.8})],7),
        emoji(1300,90,280,220,'⭐',[('slideR',0.8,{}),('travelY',1.7,{'dist':-70,'d':1.8})],7),
        pill(560,350,680,'satark rahiye, surakshit rahiye',GN,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    assert len(S)==62, len(S)
    return S

# ---------------- animation JS ----------------
def anim_js(eid, anims, st, dur):
    out=[]
    for typ, delay, p in anims:
        t = st + min(delay, dur*0.5) if typ in ('stamp','pop') else st + delay; d = p.get('d', 1.0)
        if typ=='pop': out.append(f'tl.fromTo("#{eid}",{{scale:.45,opacity:0,rotate:-5}},{{scale:1,opacity:1,rotate:0,duration:.55,ease:"back.out(1.8)"}},{t:.2f});')
        elif typ=='stamp': out.append(f'tl.fromTo("#{eid}",{{scale:2.3,opacity:0,rotate:-6}},{{scale:1,opacity:1,rotate:0,duration:.38,ease:"power4.in"}},{t:.2f});')
        elif typ=='slideL': out.append(f'tl.fromTo("#{eid}",{{x:-340,opacity:0}},{{x:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='slideR': out.append(f'tl.fromTo("#{eid}",{{x:340,opacity:0}},{{x:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='rise': out.append(f'tl.fromTo("#{eid}",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='drop': out.append(f'tl.fromTo("#{eid}",{{y:-340,opacity:0,rotate:-10}},{{y:0,opacity:1,rotate:0,duration:.7,ease:"bounce.out"}},{t:.2f});')
        elif typ=='pulse': out.append(f'tl.to("#{eid}",{{scale:1.09,duration:.62,yoyo:true,repeat:12,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='floaty': out.append(f'tl.to("#{eid}",{{y:-{p.get("y",14)},duration:{d},yoyo:true,repeat:12,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='bounce': out.append(f'tl.to("#{eid}",{{y:-{p.get("y",28)},duration:{d},yoyo:true,repeat:14,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='sway': out.append(f'tl.to("#{eid}",{{rotate:{p.get("r",10)},duration:{d},yoyo:true,repeat:14,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='ring': out.append(f'tl.to("#{eid}",{{rotate:11,duration:.17,yoyo:true,repeat:26,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='shake': out.append(f'tl.to("#{eid}",{{x:13,duration:.11,yoyo:true,repeat:30,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='spin': out.append(f'tl.to("#{eid}",{{rotate:360,duration:{d},repeat:6,ease:"none"}},{t:.2f});')
        elif typ=='blink': out.append(f'tl.to("#{eid}",{{opacity:.25,duration:.42,yoyo:true,repeat:16,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelX': out.append(f'tl.to("#{eid}",{{x:{p["dist"]},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelY': out.append(f'tl.to("#{eid}",{{y:{p["dist"]},duration:{d},yoyo:true,repeat:7,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelXY': out.append(f'tl.to("#{eid}",{{x:{p["x"]},y:{p["y"]},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='draw': out.append(f'tl.fromTo("#{eid}",{{scaleX:0}},{{scaleX:1,duration:1.05,ease:"power2.out"}},{t:.2f});')
        elif typ=='drawY': out.append(f'tl.fromTo("#{eid}",{{scaleY:0}},{{scaleY:1,duration:1.05,ease:"power2.out"}},{t:.2f});')
        elif typ=='drawC': out.append(f'tl.fromTo("#{eid}",{{scaleX:0,opacity:1}},{{scaleX:1,opacity:1,duration:.5,ease:"power4.in"}},{t:.2f});')
        elif typ=='grow': out.append(f'tl.to("#{eid}",{{scale:{p.get("to",1.15)},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='shrink': out.append(f'tl.to("#{eid}",{{scale:{p.get("to",0.82)},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flipY': out.append(f'tl.to("#{eid}",{{rotateY:360,duration:{d},repeat:4,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flipX': out.append(f'tl.to("#{eid}",{{rotateX:360,duration:{d},repeat:4,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='doorOpen': out.append(f'tl.to("#{eid}",{{rotateY:{p.get("r",-52)},duration:1.0,yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='scanY': out.append(f'tl.to("#{eid}",{{y:{p["dist"]},duration:{d},yoyo:true,repeat:7,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flash': out.append(f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:.85,duration:.16,yoyo:true,repeat:7,ease:"power1.inOut"}},{t:.2f});')
        elif typ=='dim': out.append(f'tl.to("#{eid}",{{opacity:.38,scale:.96,duration:.8,ease:"power2.out"}},{t:.2f});')
        elif typ=='handSpin': out.append(f'tl.to("#{eid} .hand",{{rotate:330,duration:{max(dur-delay,1):.2f},ease:"none"}},{t:.2f});')
        elif typ=='counter':
            out.append(f'const {eid}c={{v:{p["from"]}}};tl.to({eid}c,{{v:{p["to"]},duration:{max(dur-delay-0.3,0.8):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("{eid}").textContent="$"+Math.round({eid}c.v)+"{p.get("suffix","")}";}}}},{t:.2f});')
        else: raise ValueError(typ)
    return out

def build_html(scenes, starts, ends, durs, total):
    specs = scene_specs()
    sections=[]; js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
                     f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i,(sc,spec) in enumerate(zip(scenes,specs)):
        st,en,dur = starts[i],ends[i],durs[i]
        title=sc['title']
        tfs = 104 if len(title)<=16 else (92 if len(title)<=22 else (80 if len(title)<=28 else 68))
        caplen=len(sc['subtitle'])
        cfs = 46 if caplen<=62 else (42 if caplen<=86 else 38)
        els=[backdrop(i)]+dots(i)+spec
        html_els=[]
        for j,e in enumerate(els):
            eid=f's{i+1}e{j}'
            html_els.append(f'<div class="abs {e["cls"]}" id="{eid}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px;z-index:{e["z"]};{e["style"]}">{e["inner"]}</div>')
            js += anim_js(eid, e['anims'], st, dur)
            if 'data-fill' in e['inner']:
                frac=float(e['inner'].split('data-fill="')[1].split('"')[0])
                js.append(f'tl.fromTo("#{eid} .mfill",{{scaleX:0}},{{scaleX:{frac},duration:{max(dur-1.0,1.2):.2f},ease:"power2.out"}},{st+0.85:.2f});')
                js.append(f'tl.to("#{eid} .mfill",{{scaleX:{frac*0.88:.3f},duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+dur-0.6:.2f});')
        sections.append(
            f'<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0">'
            f'<div class="title" id="title{i+1}" style="font-size:{tfs}px">{H.escape(title)}</div>'
            f'<div class="visual">{"".join(html_els)}</div>'
            f'<div class="caption" id="cap{i+1}"><span style="font-size:{cfs}px">{sc["cap"]}</span></div></section>')
        js.append(f'tl.fromTo("#title{i+1}",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});')
        js.append(f'tl.fromTo("#cap{i+1}",{{y:56,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{st+0.1:.2f});')
        js.append(f'tl.to("#cap{i+1}",{{opacity:0,duration:.25}},{st+dur+0.85:.2f});')
    js.append('window.__timelines["main"]=tl;')
    html=f"""<!doctype html><html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1920, height=1080"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1920" data-height="1080">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">FAKE INTERVIEW</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'HINDI MEIN' not in html
    open('index.html','w').write(html)
    print('html built total',round(total,2),'html KB',len(html)//1024)

def mix_audio(starts,total):
    inputs=[];filters=[]
    for i,st in enumerate(starts):
        inputs+=['-i',f'audio/s{i+1:02d}.mp3']
        filters.append(f'[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[v{i}]')
    n=len(starts)
    inputs+=['-stream_loop','-1','-i',os.path.join(STUDIO,'assets/music/soft-pad-night.mp3')]
    filters.append(f'[{n}:a]volume=0.08,atrim=0:{total:.2f}[mus]')
    whoosh_at=[starts[0]+0.15,starts[2],starts[8],starts[13],starts[17],starts[24],starts[34],starts[47],starts[58]]
    for j,wt in enumerate(whoosh_at):
        inputs+=['-i',os.path.join(STUDIO,'assets/sfx/whoosh.mp3')]
        filters.append(f'[{n+1+j}:a]volume=0.30,adelay={int(wt*1000)}|{int(wt*1000)}[w{j}]')
    labels=''.join(f'[v{i}]' for i in range(n))+'[mus]'+''.join(f'[w{j}]' for j in range(len(whoosh_at)))
    filters.append(f'{labels}amix=inputs={n+1+len(whoosh_at)}:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,atrim=0:{total:.2f}[out]')
    subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(filters),
                    '-map','[out]','-c:a','aac','-b:a','160k','final.m4a'],check=True)
    print('audio mixed final.m4a')

def thumbnail():
    from PIL import Image, ImageDraw, ImageFont
    W,Hh=1280,720
    img=Image.new('RGB',(W,Hh),(2,6,15)); d=ImageDraw.Draw(img,'RGBA')
    for x in range(0,W,72): d.line([(x,0),(x,Hh)],fill=(61,242,255,26),width=2)
    for y in range(0,Hh,72): d.line([(0,y),(W,y)],fill=(61,242,255,26),width=2)
    d.ellipse([-260,-300,520,420],fill=(255,42,60,52))
    d.ellipse([820,340,1560,1020],fill=(0,160,255,52))
    cond='fonts/NotoSansDisplay-CondensedBold.ttf'; sansb='fonts/NotoSans-Bold.ttf'
    d.rounded_rectangle([48,40,470,112],36,fill=(90,0,12),outline=(255,42,60),width=4)
    d.text((76,56),'AIVI DARKNET',font=ImageFont.truetype(sansb,40),fill=(255,255,255))
    d.rounded_rectangle([900,40,1232,112],36,fill=(2,20,40),outline=(61,242,255),width=4)
    d.text((938,56),'FAKE INTERVIEW',font=ImageFont.truetype(sansb,32),fill=(255,215,219))
    d.text((52,138),'FAKE',font=ImageFont.truetype(cond,178),fill=(255,255,255),
           stroke_width=3,stroke_fill=(255,42,60))
    d.text((52,312),'INTERVIEW!',font=ImageFont.truetype(cond,148),fill=(255,42,60),
           stroke_width=3,stroke_fill=(255,255,255))
    d.rounded_rectangle([52,538,720,640],24,fill=(255,233,60))
    d.text((84,556),'CODE TEST JAAL',font=ImageFont.truetype(cond,72),fill=(20,10,0))
    # laptop + warning right side
    d.rounded_rectangle([848,238,1220,492],26,fill=(3,18,36),outline=(61,242,255),width=7)
    d.rectangle([830,492,1236,526],fill=(18,49,79))
    for j,ln in enumerate(['$ git clone repo','> code chalao?','MALWARE!']):
        d.text((876,272+j*72),ln,font=ImageFont.truetype(sansb,40),
               fill=(255,90,110) if j==2 else (125,211,252))
    d.ellipse([1052,120,1212,280],fill=(255,42,60),outline=(255,255,255),width=6)
    d.text((1104,148),'!',font=ImageFont.truetype(cond,110),fill=(255,255,255))
    img.save('thumbnail.jpg',quality=92)
    print('thumbnail.jpg 1280x720')

def upload_pack(total):
    txt=f"""AIVI DARKNET — Upload Pack (FINAL CHECK PENDING — APPROVED nahi hai, Final Check ke baad hi upload)
Channel: @AIVIDARKNET (Long video, 1920x1080, {total:.0f} second)
Style: Style 2 Dark Neon Terminal (wajah: FBI / North-Korea-linked hacker group, malware code-test — technical/hacker content)
File: AIVI-Long-CITA-Lab-Fake-Interview.mp4 | Thumbnail: thumbnail.jpg

TITLE:
Fake Interview Ka Code Test Jaal! Nakli Company Ne Developer Ko Phansaya | AIVI DARKNET

DESCRIPTION:
Doston, socho — ek chamakti hui company, LinkedIn par job listing, recruiter ka message, aur phir interview mein ek code test. Lekin FBI ki warning ke mutabik CITA Lab naam ki ye company nakli thi, aur code test hi asli jaal tha!

Is video mein aasan Hinglish mein samjhenge: nakli company kaise asli jaisi lagi, DevOps employees nishana kyun bane, repo clone karke code chalane se malware aur credentials chori ka khatra kaise bana, aur sabse zaroori — apne aap ko kaise bachayein. Domain jaanch, recruiter verify, alag test machine ya VM, aur galti ho jaye toh recovery ke kadam bhi poore diye hain.

Dhyaan rahe: North Korea se link report ke mutabik bataya gaya hai aur inkaar bhi record par hai. $6.3 billion wala sambandh Bloomberg reporting hai, pakka saboot wala daava hum nahi kar rahe. CITA Lab ka infrastructure October 2026 tak offline ho chuka tha — ye video tareeke se bachav par hai, taaki naam badalkar aane wala jaal bhi pehchana ja sake.

Agar aap developer hain toh ye video apne doston tak zaroor pahunchaiye. Aisi hi aasan bhasha mein cyber security seekhne ke liye AIVI DARKNET se judiye. Satark rahiye, surakshit rahiye!

TAGS:
fake interview scam, code test malware, CITA Lab, TraderTraitor, FBI warning, developer job scam, DevOps security, crypto company hack, interview code test, nakli company, job scam hindi, cyber security hindi, ethical hacking hindi, AIVI DARKNET, Contagious Interview, git clone malware, credential chori, VM test machine, developer safety

PINNED COMMENT:
Doston, ek sawal — agar interview mein koi company aapko apne laptop par code chalane ko bole, toh aap kya karoge? Comment mein batao. Aur yaad rakho: company jaanchiye, code alag machine mein rakhiye, shak ho toh ruk jaiye. Video doston ko share karna mat bhoolna!

SETTINGS: Made for kids: No | AI/altered content disclosure: Yes | Language: Hindi | Category: Education | Comments: On
STATUS: FINAL CHECK PENDING — Agent: Final Check APPROVED ke bina upload nahi.
"""
    open('upload-pack.txt','w').write(txt)
    print('upload-pack.txt ready')

if __name__=='__main__':
    scenes=parse()
    starts,ends,durs,total=make_voice(scenes)
    build_html(scenes,starts,ends,durs,total)
    mix_audio(starts,total)
    thumbnail(); upload_pack(total)
    print('BUILD DONE total',total)
