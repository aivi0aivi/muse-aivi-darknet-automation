# -*- coding: utf-8 -*-
"""v4 animation rebuild: Telegram ValleyRAT + Mailbird Shorts (Style 1 Cream).
A DIFFERENT animated graphic per scene, related to the script's key words (Boss animation lock,
Redis demo level). Voice/audio timings unchanged, never a footer."""
import json, os, html as H

BASE = os.path.expanduser('~/workspace/faceless-reel-studio/scenes')
INK='#201713'; OR='#EA580C'; AM='#F59E0B'; RD='#DC2626'; GN='#16A34A'; BL='#0284C7'; SK='#38BDF8'; PU='#7C3AED'; PK='#DB2777'; TE='#0F766E'

CSS = """
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#FFF6E9;font-family:Sans,sans-serif}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;color:#201713;
background:radial-gradient(1200px 800px at 90% 0%,rgba(249,115,22,.30) 0%,rgba(255,246,233,0) 55%),
radial-gradient(1100px 900px at 0% 100%,rgba(245,158,11,.34) 0%,rgba(255,246,233,0) 55%),#FFF6E9}
#progress{position:absolute;top:0;left:0;height:12px;width:1080px;background:linear-gradient(90deg,#EA580C,#F59E0B);box-shadow:0 0 18px rgba(234,88,12,.55);transform-origin:left;z-index:60}
#badge{position:absolute;top:40px;left:56px;z-index:60;font-family:SansB;font-size:38px;letter-spacing:2px;color:#201713}
#badge i{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EA580C;box-shadow:0 0 14px rgba(234,88,12,.7);margin-right:14px}
#topic{position:absolute;top:36px;right:56px;z-index:60;font-family:SansB;font-size:30px;color:#9A3412;background:#FFFFFF;border:3px solid #EA580C;padding:12px 28px;border-radius:999px;box-shadow:0 8px 24px rgba(154,52,18,.18)}
.scene{position:absolute;inset:0;z-index:5}
.title{position:absolute;top:148px;left:40px;width:1000px;font-family:Cond,sans-serif;color:#201713;letter-spacing:1px;text-align:center;line-height:1.04;text-shadow:0 3px 0 rgba(249,115,22,.28);z-index:20}
.visual{position:absolute;top:400px;left:40px;width:1000px;height:800px;z-index:10}
.caption{position:absolute;top:1280px;left:0;right:0;padding:0 40px;text-align:center;z-index:40}
.caption span{display:inline-block;background:#201713;border:3px solid #EA580C;color:#FFFFFF;font-family:SansB;line-height:1.32;padding:18px 42px;border-radius:28px;max-width:940px;box-shadow:0 16px 34px rgba(32,23,19,.30)}
.caption b{color:#FDE047}
#deco{position:absolute;left:0;right:0;bottom:0;height:300px;z-index:1;display:flex;align-items:flex-end;gap:14px;padding:0 36px}
.dbar{flex:1;border-radius:10px 10px 0 0;opacity:.22}
.abs{position:absolute}
.blob{border-radius:50%}
.card{background:#FFFFFF;border:5px solid #EA580C;border-radius:32px;box-shadow:0 18px 40px rgba(120,53,15,.20);text-align:center}
.ic{line-height:1.18;text-align:center}
.lb{font-family:SansB;text-align:center;line-height:1.2}
.sub{font-family:Sans;text-align:center;color:#57534E;line-height:1.25}
.pill{border-radius:999px;padding:18px 30px;font-family:SansB;color:#FFFFFF;text-align:center;box-shadow:0 14px 30px rgba(120,53,15,.28);line-height:1.15}
.bubble{background:#FFFFFF;border:4px solid #38BDF8;border-radius:30px;padding:20px 26px;font-family:SansB;line-height:1.25;box-shadow:0 12px 28px rgba(2,132,199,.22)}
.phone{background:#111827;border-radius:56px;padding:16px;box-shadow:0 24px 50px rgba(32,23,19,.35)}
.screen{background:linear-gradient(180deg,#E0F2FE,#FFF7ED);border-radius:42px;width:100%;height:100%;position:relative;overflow:hidden}
.lap{background:#1F2937;border-radius:28px;padding:16px;box-shadow:0 24px 50px rgba(32,23,19,.35)}
.lapscreen{background:linear-gradient(180deg,#EFF6FF,#FFF7ED);border-radius:16px;width:100%;height:100%;position:relative;overflow:hidden}
.lapbase{background:#374151;border-radius:0 0 22px 22px}
.paper{background:#FFFFFF;border:4px solid #F59E0B;border-radius:14px;box-shadow:0 10px 24px rgba(120,53,15,.20)}
.paper i{display:block;height:12px;border-radius:6px;background:#FDE68A;margin:16px 18px}
.meter{height:66px;border:5px solid #201713;border-radius:999px;overflow:hidden;background:#FFFFFF}
.mfill{height:100%;transform-origin:left center}
.track{height:56px;border:5px solid #201713;border-radius:999px;overflow:hidden;background:#FFFFFF}
.line{height:9px;border-radius:5px;transform-origin:left center}
.dash{background:repeating-linear-gradient(90deg,#16A34A 0 28px,transparent 28px 46px)}
.dashr{background:repeating-linear-gradient(90deg,#DC2626 0 28px,transparent 28px 46px)}
.dot{border-radius:50%;box-shadow:0 0 22px rgba(234,88,12,.8)}
.ringc{border-radius:50%}
.cursor{clip-path:polygon(0 0,100% 62%,58% 68%,76% 100%,56% 100%,40% 72%,0 100%)}
.magring{border:14px solid #0284C7;border-radius:50%;background:rgba(186,230,253,.35)}
.maghandle{background:#0284C7;border-radius:10px;transform:rotate(45deg)}
.checkrow{display:flex;gap:22px;align-items:center;background:#FFFFFF;border:4px solid #16A34A;border-radius:24px;padding:20px 28px;box-shadow:0 12px 28px rgba(22,101,52,.18)}
.tick{flex:0 0 64px;width:64px;height:64px;border-radius:50%;background:#16A34A;color:#FFF;font-size:40px;text-align:center;line-height:64px;font-family:SansB}
.rowtx{font-family:SansB;line-height:1.2}
.door{background:linear-gradient(180deg,#FFEDD5,#FED7AA);border:6px solid #9A3412;border-radius:20px 20px 6px 6px;transform-origin:left center;box-shadow:0 16px 36px rgba(120,53,15,.25)}
.knob{position:absolute;right:22px;top:46%;width:30px;height:30px;border-radius:50%;background:#EA580C}
.term{background:#0B1120;border-radius:24px;padding:26px 30px;box-shadow:0 18px 40px rgba(11,17,32,.4);overflow:hidden}
.term div{color:#7DD3FC;font-family:monospace;line-height:1.6;white-space:nowrap}
.term div b{color:#FDE047}
.big{font-family:Cond,sans-serif;text-align:center;line-height:1.05}
.flash{background:#FFFFFF;border-radius:24px}
.scanbar{height:26px;border-radius:13px;background:linear-gradient(90deg,transparent,#22C55E,transparent);box-shadow:0 0 30px rgba(34,197,94,.8)}
.crossbar{height:34px;border-radius:17px;background:#DC2626;transform-origin:center;box-shadow:0 10px 24px rgba(220,38,38,.4)}
.disc{border-radius:50%;background:conic-gradient(#38BDF8,#E0F2FE,#0284C7,#E0F2FE,#38BDF8);border:6px solid #0284C7;box-shadow:0 20px 44px rgba(2,132,199,.35)}
.dischole{position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;background:#FFF6E9;border:6px solid #0284C7}
.clockface{border-radius:50%;background:#FFFFFF;border:10px solid #201713;box-shadow:0 20px 44px rgba(32,23,19,.25)}
.hand{position:absolute;left:50%;bottom:50%;width:16px;margin-left:-8px;border-radius:8px;background:#DC2626;transform-origin:50% 100%}
.hand2{position:absolute;left:50%;bottom:50%;width:12px;margin-left:-6px;border-radius:6px;background:#201713;transform-origin:50% 100%}
.calhead{border-radius:24px 24px 0 0;color:#FFF;font-family:Cond;text-align:center}
.gridcell{border-radius:14px;border:4px solid #F59E0B;background:#FFFFFF}
.awning{background:repeating-linear-gradient(90deg,#EA580C 0 70px,#FFF7ED 70px 140px);border:5px solid #9A3412;border-radius:18px}
.counter{background:linear-gradient(180deg,#B45309,#92400E);border-radius:18px;box-shadow:0 18px 40px rgba(120,53,15,.35)}
"""

# element: (x,y,w,h, inner_html, cls, style, anims)  anims=[(type,delay,params)]
def E(x,y,w,h,inner='',cls='',style='',anims=None,z=5):
    return dict(x=x,y=y,w=w,h=h,inner=inner,cls=cls,style=style,anims=anims or [],z=z)

def card(x,y,w,h,icon,label,sub='',color=OR,ics=120,lbs=40,anims=None,z=5,icon_style=''):
    inner=f'<div class="ic" style="font-size:{ics}px;width:{int(ics*1.18)}px;height:{int(ics*1.22)}px;margin:{max(10,(h-ics*1.18-lbs*1.4)//2)}px auto 0;{icon_style}">{icon}</div>'
    if label: inner+=f'<div class="lb" style="font-size:{lbs}px;color:{INK}">{label}</div>'
    if sub: inner+=f'<div class="sub" style="font-size:30px;margin-top:6px">{sub}</div>'
    return E(x,y,w,h,inner,'card',f'border-color:{color}',anims,z)

def pill(x,y,w,text,bg=RD,fs=40,anims=None,z=8):
    return E(x,y,w,86,text,'pill',f'background:{bg};font-size:{fs}px',anims,z)

def emoji(x,y,w,size,glyph,anims=None,z=6,extra=''):
    return E(x,y,w,int(size*1.25),glyph,'ic',f'font-size:{size}px;{extra}',anims,z)

def phone(x,y,w,h,anims=None,z=3,head=''):
    inner=f'<div class="screen">'
    if head: inner+=f'<div style="position:absolute;top:0;left:0;right:0;height:74px;background:#0284C7;color:#FFF;font-family:SansB;font-size:34px;text-align:center;line-height:74px">{head}</div>'
    inner+='</div>'
    return E(x,y,w,h,inner,'phone','',anims,z)

def laptop(x,y,w,h,anims=None,z=3):
    return [E(x,y,w,h,'<div class="lapscreen"></div>','lap','',anims,z),
            E(x-36,y+h,w+72,34,'','lapbase','',anims,z)]

def bubble(x,y,w,text,fs=38,anims=None,z=7,border=SK):
    return E(x,y,w,int(fs*2.7),text,'bubble',f'font-size:{fs}px;border-color:{border}',anims,z)

def meter(x,y,w,fill_pct,color,label,anims_fill_delay=0.7):
    return [E(x,y,w,52,label,'lb',f'font-size:38px;text-align:left;color:{INK}',[('slideL',0.35,{})],6),
            E(x,y+58,w,66,f'<div class="mfill" data-fill="{fill_pct}" style="width:100%;background:linear-gradient(90deg,{AM},{color})"></div>','meter','',[('pop',0.45,{})],6)]

def checklist(x,y,w,rows,delay0=0.6,color=GN):
    out=[]
    for i,r in enumerate(rows):
        out.append(E(x,y+i*122,w,104,f'<div class="tick">✓</div><div class="rowtx" style="font-size:34px">{r}</div>',
                     'checkrow',f'border-color:{color}',[('slideR',delay0+i*0.38,{}),('floaty',delay0+i*0.38+0.7,{'d':1.1+i*0.17,'y':8})],7))
    return out

def backdrop(i):
    cols=['rgba(249,115,22,.16)','rgba(56,189,248,.16)','rgba(245,158,11,.18)','rgba(22,163,74,.14)','rgba(220,38,38,.12)','rgba(124,58,237,.13)']
    pos=[(-180,-160),(560,-200),(-220,420),(600,430),(240,-260),(-160,120)]
    x,y=pos[i%6]; c=cols[i%6]
    return E(x,y,640,640,'','blob',f'background:{c}',[('floaty',0,{'d':2.6,'y':26})],1)

def dots(i):
    out=[]
    for j in range(5):
        x=(i*137+j*211)%920+30; y=(i*89+j*167)%700+30
        out.append(E(x,y,20,20,'','dot',f'background:{[OR,AM,SK,GN,PK][j%5]}',[('floaty',j*0.2,{'d':1.3+j*0.23,'y':30})],2))
    return out

# ---------------- TELEGRAM 28 scene ----------------
def telegram_scenes():
    S=[]
    # 1 phone chat bubble + remote hand
    S.append([phone(70,20,440,760,[('slideL',0.08,{})],3,'Telegram'),
        bubble(105,150,370,'Order file aaya hai 📎',36,[('pop',0.45,{}),('floaty',1.1,{'d':1.2,'y':10})]),
        bubble(105,320,370,'📦 ORDER.zip',44,[('pop',0.95,{}),('bounce',1.6,{'d':0.62,'y':26})]),
        emoji(590,120,340,250,'✋',[('slideR',1.3,{}),('sway',2.0,{'d':0.8,'r':14})]),
        E(540,470,420,9,'','line dashr','',[('draw',1.7,{})],4),
        E(545,455,38,38,'','dot',f'background:{RD}',[('travelX',1.9,{'dist':360,'d':1.5})],9),
        pill(545,580,430,'⚠️ CONTROL GAYA',RD,40,[('stamp',1.9,{}),('pulse',2.8,{})])])
    # 2 shop counter, slips falling, invoice flip (v5 patch: slips in the middle, shop/invoice labels open; wide pill, text on one line)
    S.append([E(60,20,880,100,'','awning','',[('slideL',0.08,{})],3),
        card(60,150,300,290,'🏪','DUKAAN','',OR,115,42,[('pop',0.3,{}),('floaty',1.0,{'d':1.3,'y':12})]),
        card(640,150,300,290,'🧾','INVOICE','₹ wala kagaz',AM,110,42,[('pop',0.55,{}),('flipY',1.4,{'d':2.2})]),
        E(385,430,130,165,'<i></i><i></i><i></i>','paper','',[('fall',0.7,{'dist':140,'d':1.7})],6),
        E(440,405,130,165,'<i></i><i></i><i></i>','paper','',[('fall',1.15,{'dist':160,'d':1.9})],6),
        E(495,430,130,165,'<i></i><i></i><i></i>','paper','',[('fall',1.6,{'dist':140,'d':1.6})],6),
        E(90,615,820,150,'','counter','',[('rise',0.15,{})],4),
        pill(270,690,460,'roz order aate hain',OR,36,[('pop',1.9,{}),('pulse',2.6,{})])])
    # 3 map pin + calendar October
    S.append([card(50,60,440,440,'🌍','','',SK,260,40,[('pop',0.15,{}),('floaty',0.9,{'d':1.6,'y':14})]),
        emoji(425,30,140,140,'📍',[('drop',0.7,{}),('bounce',1.5,{'d':0.7,'y':30})],9),
        E(580,60,370,440,'<div class="calhead" style="background:#EA580C;font-size:64px;padding:18px 0">OCT</div>'
          +''.join(f'<div class="gridcell" style="position:absolute;left:{34+(j%4)*84}px;top:{150+(j//4)*84}px;width:64px;height:64px;{"background:#FDE047" if j==10 else ""}"></div>' for j in range(12)),
          'card','overflow:hidden;padding:0',[('pop',0.4,{}),('flipX',1.3,{'d':2.4})]),
        pill(240,580,520,'📍 BELARUS MEIN PAKDA',BL,38,[('stamp',1.8,{}),('pulse',2.5,{})]),
        E(120,700,760,9,'','line dash','',[('draw',2.0,{})],4)])
    # 4 fox shadow + medium meter
    S.append([emoji(90,40,480,340,'🦊',[('slideL',0.15,{}),('sway',1.0,{'d':1.1,'r':7}),('floaty',1.0,{'d':1.4,'y':16})]),
        card(620,90,320,300,'🔍','Kaspersky','jaanch wali team',PU,130,40,[('pop',0.6,{}),('floaty',1.3,{'d':1.25,'y':12})]),
        pill(620,440,320,'Silver Fox group?',PU,34,[('stamp',1.5,{}),('pulse',2.2,{})])] +
        meter(110,560,780,0.5,AM,'confidence — aadha pakka'))
    # 5 phishing hook
    S.append([bubble(70,55,860,'Sirf aapke liye khaas offer! 🎁',58,[('pop',0.15,{}),('grow',0.9,{'to':1.08,'d':2.6})],7),
        E(492,250,10,300,'','line','background:#78716C;transform-origin:top',[('drawY',0.8,{})],4),
        emoji(430,500,140,120,'🪝',[('drop',1.0,{}),('sway',1.7,{'d':0.9,'r':18})],8),
        emoji(120,660,200,120,'🐟',[('slideL',0.9,{}),('travelX',1.6,{'dist':380,'d':2.4})],7),
        pill(50,690,340,'kaanta latka hai!',RD,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 6 ZIP file zipper opening
    S.append([card(240,40,520,480,'📁','ORDER.zip','purchase order ke naam par',AM,240,54,[('pop',0.15,{}),('floaty',0.9,{'d':1.5,'y':14})]),
        E(270,300,220,44,'','pill','background:#F59E0B;padding:0',[('travelX',1.2,{'dist':-150,'d':1.8,'once':1})],8),
        E(510,300,220,44,'','pill','background:#EA580C;padding:0',[('travelX',1.2,{'dist':150,'d':1.8,'once':1})],8),
        pill(668,55,318,'PURCHASE ORDER',OR,34,[('stamp',0.9,{'r':-8}),('pulse',1.7,{})]),
        pill(280,600,440,'zip khul rahi hai…',RD,40,[('pop',1.8,{}),('pulse',2.5,{})])])
    # 7 shortcut jumping out
    S.append([card(50,150,360,400,'📁','ZIP khula','',AM,170,42,[('slideL',0.15,{}),('shrink',1.4,{'to':0.82,'d':2.0})]),
        card(520,80,420,480,'📄','shortcut','andar chhupa tha',RD,230,50,[('drop',0.8,{}),('bounce',1.6,{'d':0.66,'y':34})]),
        E(882,50,108,108,'↗','pill',f'background:{RD};font-size:64px;padding:22px 0',[('stamp',1.5,{}),('pulse',2.2,{})],9),
        pill(230,640,540,'order nahi, shortcut tha!',RD,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 8 three-doors stage
    doors=[]
    for j in range(3):
        doors.append(E(70+j*320,120,280,480,f'<div class="lb" style="font-size:110px;margin-top:60px;color:#9A3412">{j+1}</div><div class="knob"></div>',
                       'door','',[('rise',0.15+j*0.25,{}),('doorOpen',0.9+j*0.55,{})],5))
    S.append(doors+[emoji(415,10,180,140,'🖱️',[('pop',0.4,{}),('bounce',1.0,{'d':0.6,'y':22})],8),
        pill(150,660,700,'⚠️ VALLEYRAT AA GAYA',RD,40,[('stamp',1.9,{}),('pulse',3.0,{})])])
    # 9 remote laptop cursor moving around
    S.append(laptop(240,90,620,460,[('rise',0.12,{})])+
        [E(300,170,500,26,'','pill','background:#BAE6FD;padding:0',[('draw',0.7,{})],5),
         E(300,240,380,26,'','pill','background:#FDE68A;padding:0',[('draw',0.95,{})],5),
         E(300,310,440,26,'','pill','background:#FECACA;padding:0',[('draw',1.2,{})],5),
         E(330,380,64,84,'','cursor',f'background:{RD}',[('travelXY',0.9,{'x':420,'y':-180,'d':2.2})],9),
         emoji(30,300,190,150,'📡',[('pop',0.5,{}),('pulse',1.3,{})],7),
         E(190,380,120,9,'','line dashr','',[('draw',1.1,{})],4),
         pill(260,650,520,'cursor khud ghum raha hai',RD,38,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 10 data bag + terminal command
    S.append([card(600,120,340,420,'🎒','hamlaawar ka bag','',RD,200,38,[('slideR',0.4,{}),('pulse',1.4,{})]),
        E(90,90,170,210,'<i></i><i></i><i></i>','paper','',[('travelXY',0.8,{'x':430,'y':120,'d':2.0})],7),
        E(300,60,170,210,'<i></i><i></i><i></i>','paper','',[('travelXY',1.25,{'x':330,'y':170,'d':2.0})],7),
        E(120,330,170,210,'<i></i><i></i><i></i>','paper','',[('travelXY',1.7,{'x':420,'y':60,'d':1.9})],7),
        E(70,570,560,190,'<div>&gt; command chal raha…</div><div>data copy <b>ho raha</b></div>','term','font-size:34px',[('rise',0.9,{})],6),
        pill(660,600,300,'data ikattha!',RD,38,[('stamp',1.9,{}),('pulse',2.9,{})])])
    # 11 screenshot flash + copy flying + eye
    S.append([E(90,80,620,460,'<div style="position:absolute;left:60px;bottom:60px;width:80px;height:180px;background:#38BDF8;border-radius:12px 12px 0 0"></div>'
          '<div style="position:absolute;left:190px;bottom:60px;width:80px;height:280px;background:#F59E0B;border-radius:12px 12px 0 0"></div>'
          '<div style="position:absolute;left:320px;bottom:60px;width:80px;height:220px;background:#16A34A;border-radius:12px 12px 0 0"></div>'
          '<div style="position:absolute;left:450px;bottom:60px;width:80px;height:330px;background:#DC2626;border-radius:12px 12px 0 0"></div>',
          'card','border-color:#0284C7',[('pop',0.15,{})],4),
        E(90,80,620,460,'','flash','',[('flash',1.0,{})],8),
        card(640,300,300,300,'🖼️','copy','',PU,140,42,[('pop',1.3,{}),('travelXY',2.0,{'x':40,'y':-90,'d':1.8})],7),
        emoji(795,20,170,140,'👁️',[('pop',0.7,{}),('blink',1.5,{})],8),
        pill(240,640,520,'📸 screen copy gayi',PU,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 12 apps in the dustbin
    S.append([card(50,60,280,300,'✈️','Telegram','',SK,130,40,[('pop',0.2,{}),('fall',1.2,{'dist':330,'d':1.8})]),
        card(360,40,280,300,'💬','QQ','',PU,130,40,[('pop',0.45,{}),('fall',1.55,{'dist':350,'d':1.8})]),
        card(670,60,280,300,'🌐','Browser','',BL,130,40,[('pop',0.7,{}),('fall',1.9,{'dist':330,'d':1.8})]),
        emoji(405,475,200,175,'🗑️',[('rise',0.5,{}),('sway',1.4,{'d':0.9,'r':8})],6),
        pill(330,722,340,'❌ DELETE',RD,42,[('stamp',1.9,{}),('pulse',3.2,{})])])
    # 13 restart power spinning, warning back
    S.append([E(270,60,460,460,'<div class="ic" style="font-size:300px;color:#DC2626;margin-top:52px">⏻</div>','clockface','',[('pop',0.15,{}),('spin',1.0,{'d':2.6})]),
        E(240,30,520,520,'','ringc',f'border:12px dashed {AM}',[('spinRev',0.8,{'d':5.0})],3),
        pill(250,610,500,'⚠️ warning wapas aa gayi',RD,40,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 14 December calendar + ISO disc spinning
    S.append([E(50,90,360,440,'<div class="calhead" style="background:#0284C7;font-size:64px;padding:18px 0">DEC</div>'
          +''.join(f'<div class="gridcell" style="position:absolute;left:{30+(j%4)*80}px;top:{150+(j//4)*84}px;width:60px;height:60px;border-color:#38BDF8;{"background:#BAE6FD" if j==6 else ""}"></div>' for j in range(12)),
          'card','overflow:hidden;padding:0;border-color:#0284C7',[('pop',0.2,{}),('flipX',1.2,{'d':2.4})]),
        E(540,80,400,400,'<div class="dischole"></div>','disc','',[('pop',0.5,{}),('spin',1.2,{'d':2.2})]),
        bubble(455,540,510,'web message se aayi file',32,[('pop',1.4,{}),('floaty',2.1,{'d':1.2,'y':10})]),
        pill(90,600,320,'ISO file',BL,42,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 15 Unit42 magnifier + meter higher
    S.append([card(90,70,440,440,'📄','file jaanch','',PU,220,44,[('pop',0.15,{}),('floaty',0.9,{'d':1.5,'y':12})]),
        E(430,75,300,300,'','magring','',[('travelXY',0.8,{'x':-190,'y':125,'d':2.2})],9),
        E(660,335,150,34,'','maghandle','',[('travelXY',0.8,{'x':-190,'y':125,'d':2.2})],9),
        pill(620,90,330,'Unit 42',PU,46,[('stamp',0.9,{}),('pulse',1.7,{})])] +
        meter(110,570,780,0.85,RD,'confidence — is baar zyada'))
    # 16 file trap closing
    S.append([card(300,110,400,440,'📦','order file','',OR,210,46,[('pop',0.15,{}),('pulse',1.0,{})]),
        E(190,60,620,620,'','ringc',f'border:10px dashed {RD}',[('shrink',0.8,{'to':0.78,'d':2.6})],7),
        E(150,380,700,10,'','line','background:#DC2626;transform:rotate(24deg)',[('draw',1.0,{})],8),
        E(150,380,700,10,'','line','background:#DC2626;transform:rotate(-24deg)',[('draw',1.25,{})],8),
        E(495,60,10,640,'','line','background:#DC2626;transform-origin:top',[('drawY',1.5,{})],8),
        pill(240,700,520,'jaal band ho raha hai',RD,40,[('stamp',1.9,{}),('pulse',2.8,{})])])
    # 17 protection shield + checklist
    S.append([emoji(60,90,420,330,'🛡️',[('pop',0.15,{}),('pulse',1.0,{}),('floaty',1.0,{'d':1.4,'y':16})]),
        pill(90,540,360,'bachav shuru!',GN,42,[('stamp',0.9,{}),('pulse',1.7,{})])] +
        checklist(505,110,465,['.lnk mat kholo','extension dekho','call confirm karo'],0.7))
    # 18 .lnk stop hand
    S.append([card(60,90,400,440,'📄','shortcut','',RD,220,48,[('slideL',0.15,{}),('shake',1.6,{})]),
        E(40,70,440,480,'','ringc',f'border:12px solid {RD}',[('pulse',0.9,{})],4),
        emoji(560,70,380,300,'✋',[('pop',0.8,{}),('sway',1.6,{'d':0.55,'r':10})],8),
        pill(300,620,400,'.lnk',RD,64,[('stamp',1.4,{}),('grow',2.1,{'to':1.22,'d':1.6})])])
    # 19 extension big highlight
    S.append([E(40,170,920,220,'order.pdf<span style="color:#DC2626;background:#FDE047;border-radius:18px;padding:0 18px">.lnk</span>',
                 'big','font-size:118px',[('pop',0.15,{}),('grow',0.9,{'to':1.1,'d':2.4})],6),
        E(600,110,280,280,'','magring','',[('travelXY',0.9,{'x':60,'y':70,'d':1.9})],9),
        E(820,350,140,32,'','maghandle','',[('travelXY',0.9,{'x':60,'y':70,'d':1.9})],9),
        pill(230,560,540,'naam ke peeche dekho 👀',AM,40,[('stamp',1.8,{}),('pulse',2.5,{})]),
        E(120,690,760,9,'','line dash','',[('draw',2.1,{})],4)])
    # 20 call confirm
    S.append([phone(300,30,400,640,[('pop',0.12,{}),('ring',0.9,{})],3,''),
        E(430,250,140,140,'📞','pill',f'background:{GN};font-size:72px;padding:30px 0',[('pop',0.8,{}),('pulse',1.6,{})],8),
        E(270,220,460,460,'','ringc',f'border:10px solid {GN}',[('expandRing',1.1,{})],4),
        emoji(740,120,210,170,'✅',[('stamp',1.7,{}),('bounce',2.4,{'d':0.7,'y':26})],8),
        pill(250,700,500,'confirm ho gaya ✓',GN,42,[('stamp',1.9,{}),('pulse',2.8,{})])])
    # 21 official path envelope -> portal
    S.append([card(50,130,360,380,'✉️','official email','',GN,190,42,[('slideL',0.15,{}),('floaty',0.9,{'d':1.3,'y':14})]),
        E(640,90,300,470,'<div class="ic" style="font-size:190px;margin-top:70px">🚪</div><div class="lb" style="font-size:42px">portal</div>',
          'door','border-color:#16A34A;background:linear-gradient(180deg,#DCFCE7,#BBF7D0)',[('slideR',0.45,{}),('doorOpen',1.5,{'r':-34})],5),
        E(400,330,260,10,'','line dash','',[('draw',1.0,{})],4),
        E(405,318,36,36,'','dot',f'background:{GN}',[('travelX',1.3,{'dist':220,'d':1.5})],9),
        pill(230,650,540,'sahi raasta yahi hai ✓',GN,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 22 net off wifi cross
    S.append([emoji(260,40,480,360,'🛜',[('pop',0.15,{}),('pulse',0.9,{})]),
        E(240,230,520,36,'','crossbar','transform:rotate(28deg)',[('drawC',1.1,{})],9),
        E(240,230,520,36,'','crossbar','transform:rotate(-28deg)',[('drawC',1.45,{})],9),
        pill(280,580,440,'net band karo!',RD,46,[('stamp',1.9,{}),('pulse',2.6,{})])])
    # 23 change password on a clean phone, old key broken, new one made
    S.append([phone(60,60,360,620,[('slideL',0.12,{})],3,'saaf device'),
        emoji(130,300,220,170,'📱',[('pop',0.6,{}),('floaty',1.3,{'d':1.2,'y':12})],7),
        emoji(465,90,210,175,'🔑',[('pop',0.7,{}),('shake',1.5,{})],7),
        E(475,180,200,16,'','crossbar','height:16px;transform:rotate(-32deg)',[('drawC',1.8,{})],9),
        emoji(765,90,210,175,'🗝️',[('drop',1.6,{}),('spin',2.4,{'d':2.4})],7),
        emoji(600,400,240,190,'🔒',[('stamp',1.9,{}),('pulse',2.9,{})],8),
        pill(480,665,470,'naya password lag gaya',GN,38,[('stamp',1.9,{}),('pulse',3.2,{})])])
    # 24 expert scan laptop + ticks
    S.append(laptop(40,110,560,420,[('slideL',0.12,{})])+
        [E(90,180,460,26,'','scanbar','',[('scanY',0.8,{'dist':300,'d':1.7})],8),
         emoji(180,250,280,200,'💻',[('pop',0.5,{}),('floaty',1.2,{'d':1.3,'y':12})],6)] +
        checklist(650,130,330,['scan','jaanch','report'],1.0) +
        [pill(200,660,520,'expert se jaanch karwao',TE,38,[('stamp',1.9,{}),('pulse',2.9,{})])])
    # 25 greed box shining, trap shadow
    S.append([E(230,90,540,540,'','ringc',f'border:12px dashed {RD}',[('grow',0.7,{'to':1.18,'d':2.6})],3),
        card(290,140,420,420,'📦','order box','chamak raha hai ✨',AM,220,46,[('pop',0.15,{}),('pulse',0.9,{}),('floaty',0.9,{'d':1.3,'y':14})]),
        emoji(110,90,150,120,'✨',[('pop',0.8,{}),('pulse',1.5,{})],8),
        emoji(760,90,150,120,'✨',[('pop',1.1,{}),('pulse',1.8,{})],8),
        pill(220,660,560,'chamkata box, peeche jaal',RD,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 26 10 second clock counter shield
    S.append([E(90,70,440,440,'<div class="hand" style="height:180px"></div><div class="hand2" style="height:130px;transform:rotate(50deg)"></div>',
                 'clockface','',[('pop',0.12,{})],4),
        E(90,70,440,440,'<div class="hand" data-hand="1" style="height:185px"></div>','abs','',[('handSpin',0.4,{})],6),
        E(590,110,360,260,'10','big',f'font-size:230px;color:{RD}',[('pop',0.3,{}),('counter',0.6,{'from':10,'to':0,'suffix':''})],7),
        E(590,390,360,70,'second ruko','lb','font-size:46px',[('slideR',0.7,{})],7),
        emoji(640,480,260,200,'🛡️',[('stamp',1.9,{}),('pulse',3.3,{})],8),
        pill(55,600,550,'ruko, socho, phir kholo',GN,36,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 27 follow button cursor click
    S.append([card(240,50,520,340,'🛡️','AIVI DARKNET','',OR,170,50,[('pop',0.12,{}),('floaty',0.9,{'d':1.4,'y':14})]),
        pill(290,470,420,'FOLLOW +',RD,56,[('pop',0.8,{}),('pulse',1.7,{})]),
        E(760,560,64,84,'','cursor',f'background:{INK}',[('travelXY',1.1,{'x':-190,'y':-70,'d':1.6})],9),
        E(600,440,170,170,'','ringc',f'border:10px solid {RD}',[('expandRing',2.2,{})],8),
        emoji(790,90,170,140,'🔔',[('pop',1.0,{}),('ring',1.8,{})],8),
        pill(250,680,500,'roz aasaan bachav seekho',OR,38,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 28 caution shield phone wave
    S.append([emoji(70,110,400,320,'🛡️',[('pop',0.12,{}),('pulse',0.9,{}),('floaty',0.9,{'d':1.4,'y':16})]),
        phone(560,60,370,600,[('slideR',0.4,{})],3,''),
        emoji(615,220,195,165,'🙂',[('pop',0.9,{}),('bounce',1.6,{'d':0.75,'y':24})],7),
        emoji(845,85,150,135,'👋',[('pop',1.2,{}),('sway',1.9,{'d':0.6,'r':22})],8),
        pill(230,660,540,'dhyaan rakho doston ✓',GN,42,[('stamp',2.0,{}),('pulse',2.7,{})])])
    return S

TG_KINDS=['tg-phone-chat-hand','tg-dukaan-slips','tg-map-calendar','tg-fox-meter','tg-phishing-hook','tg-zip-zipper','tg-shortcut-uchhal','tg-teen-darwaze','tg-remote-cursor','tg-data-bag','tg-screenshot-copy','tg-delete-trash','tg-restart-power','tg-iso-disc','tg-unit42-mag','tg-jaal-band','tg-bachav-checklist','tg-lnk-stop','tg-extension-zoom','tg-call-confirm','tg-official-rasta','tg-net-band','tg-password-chaabi','tg-expert-scan','tg-laalach-box','tg-10sec-clock','tg-follow-click','tg-savdhaan-wave']

# ---------------- MAILBIRD 28 scene ----------------
def mailbird_scenes():
    S=[]
    # 1 download 100% + hidden malware
    S.append(laptop(110,60,640,440,[('rise',0.12,{})])+
        [emoji(330,120,220,170,'⬇️',[('pop',0.5,{}),('bounce',1.2,{'d':0.65,'y':30})],7),
         E(190,360,480,56,'<div class="mfill" data-fill="1" style="width:100%;background:linear-gradient(90deg,#22C55E,#16A34A)"></div>','track','',[('pop',0.7,{})],7),
         E(725,465,230,110,'0%','big',f'font-size:84px;color:{GN}',[('pop',0.8,{}),('counter',0.9,{'from':0,'to':100,'suffix':'%'})],7),
         card(660,80,300,300,'👾','chhupa malware','',RD,150,38,[('slideR',1.6,{}),('shake',2.3,{})],8),
         pill(230,640,560,'download hua, malware bhi!',RD,40,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 2 official shield badges spinning, question
    S.append([emoji(300,60,400,320,'🛡️',[('pop',0.12,{}),('pulse',0.9,{}),('floaty',0.9,{'d':1.4,'y':14})]),
        emoji(725,85,155,130,'✅',[('stamp',0.8,{}),('pulse',1.6,{})],8),
        pill(15,150,265,'OFFICIAL',GN,38,[('pop',0.6,{}),('travelXY',1.3,{'x':0,'y':150,'d':2.2})]),
        pill(720,290,265,'OFFICIAL',BL,38,[('pop',0.85,{}),('travelXY',1.5,{'x':0,'y':130,'d':2.2})]),
        emoji(55,465,165,145,'❓',[('stamp',1.9,{}),('bounce',2.6,{'d':0.7,'y':28})],8),
        pill(250,640,500,'official matlab safe?',AM,42,[('stamp',1.9,{}),('pulse',3.0,{})])])
    # 3 phone inbox mail slide
    S.append([phone(300,20,400,740,[('pop',0.12,{})],3,'Mailbird inbox'),
        bubble(335,140,330,'✉️ naya mail',32,[('slideR',0.6,{}),('floaty',1.3,{'d':1.2,'y':9})]),
        bubble(335,300,330,'✉️ kaam ka mail',32,[('slideR',1.05,{}),('floaty',1.75,{'d':1.35,'y':9})]),
        bubble(335,460,330,'✉️ roz ka mail',32,[('slideR',1.5,{}),('floaty',2.2,{'d':1.5,'y':9})]),
        pill(45,300,240,'roz use',BL,36,[('stamp',1.2,{}),('pulse',1.9,{})]),
        pill(715,300,260,'email app',OR,36,[('stamp',1.5,{}),('pulse',2.2,{})])])
    # 4 version plate slam + copy boxes
    S.append([E(140,70,720,250,'4.38.2','big',f'font-size:210px;color:{RD};background:#FFF;border:6px solid {RD};border-radius:36px;box-shadow:0 20px 44px rgba(220,38,38,.25)',[('stamp',0.2,{}),('pulse',1.1,{})],6),
        card(60,400,260,260,'📦','copy 1','saaf',GN,120,38,[('pop',0.8,{}),('floaty',1.5,{'d':1.2,'y':11})]),
        card(370,400,260,260,'📦','copy 2','gadbad!',RD,120,38,[('pop',1.05,{}),('shake',1.8,{})]),
        card(680,400,260,260,'📦','copy 3','saaf',GN,120,38,[('pop',1.3,{}),('floaty',2.0,{'d':1.35,'y':11})]),
        pill(260,700,480,'kuch copy mein gadbad',RD,38,[('stamp',1.9,{}),('pulse',2.9,{})])])
    # 5 windows laptop installer bug crawling
    S.append(laptop(150,70,700,470,[('rise',0.12,{})])+
        [card(330,140,340,300,'📦','installer','',BL,150,42,[('pop',0.6,{}),('floaty',1.3,{'d':1.3,'y':12})],7),
         emoji(210,450,170,140,'🐛',[('pop',1.2,{}),('travelXY',1.7,{'x':520,'y':-60,'d':2.4})],9),
         pill(250,660,500,'andar chhupa keeda',RD,42,[('stamp',1.9,{}),('pulse',3.0,{})])])
    # 6 installer + update, two paths meeting
    S.append([card(50,70,330,330,'⬇️','installer','',BL,160,42,[('slideL',0.15,{}),('bounce',1.0,{'d':0.7,'y':24})]),
        card(620,70,330,330,'🔄','update','',PU,160,42,[('slideR',0.4,{}),('flipY',1.3,{'d':2.2})]),
        E(210,430,300,10,'','line dashr','transform:rotate(24deg)',[('draw',1.2,{})],4),
        E(500,560,300,10,'','line dashr','transform:rotate(-24deg)',[('draw',1.45,{})],4),
        E(215,420,36,36,'','dot',f'background:{RD}',[('travelXY',1.6,{'x':250,'y':120,'d':1.7})],9),
        E(760,420,36,36,'','dot',f'background:{RD}',[('travelXY',1.85,{'x':-250,'y':120,'d':1.7})],9),
        card(370,520,260,240,'👾','','',RD,150,40,[('stamp',1.9,{}),('shake',3.0,{})],8)])
    # 7 gift box open, shadow rising
    S.append([emoji(645,50,320,270,'👤',[('rise',1.5,{}),('sway',2.3,{'d':1.0,'r':8})],4),
        card(215,300,480,380,'🎁','software dabba','',PK,220,44,[('pop',0.15,{}),('pulse',0.95,{})],6),
        E(195,250,520,80,'','pill',f'background:{PK};padding:0',[('lid',1.1,{})],8),
        emoji(90,110,170,140,'✅',[('stamp',0.8,{}),('bounce',1.5,{'d':0.7,'y':26})],8),
        pill(240,710,520,'sahi jagah, phir dhokha?',RD,40,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 8 user cards, some red, the rest green
    cards=[]
    for j in range(6):
        x=60+(j%3)*320; y=60+(j//3)*300
        bad=j in (1,4)
        cards.append(card(x,y,280,260,'👤',f'user {j+1}','laal nishaan' if bad else 'saaf',RD if bad else GN,120,38,
                          [('pop',0.2+j*0.22,{}),('shake' if bad else 'floaty',1.4+j*0.2,{'d':1.2,'y':10})]))
        cards.append(E(x+230,y+16,50,64,'✕' if bad else '✓','pill',
                       f'background:{RD if bad else GN};font-size:36px;padding:8px 0',[('stamp',1.1+j*0.25,{}),('pulse',1.9+j*0.25,{})],9))
    S.append(cards+[pill(260,700,480,'sab infected nahi!',GN,42,[('stamp',1.9,{}),('pulse',3.3,{})])])
    # 9 scales, version vs not-sure (v5 patch: middle filled — shield + ? badge on top, big cards on both sides,
    # everything visible from the start (no entrance fade), ? badge pop, scales swaying)
    S.append([emoji(405,0,220,185,'🛡️',[('floaty',0,{'d':1.4,'y':14}),('pulse',0.6,{})],7),
        E(385,-5,250,250,'','ringc',f'border:10px dashed {TE}',[('expandRing',0.4,{})],4),
        E(645,5,105,105,'?','pill',f'background:{RD};font-size:64px;padding:16px 0;border-radius:50%',
          [('stamp',0.45,{}),('pulse',1.3,{})],9),
        E(90,205,820,22,'','pill',f'background:{INK};padding:0',[('sway',0,{'d':1.4,'r':5})],5),
        E(470,225,60,335,'','pill',f'background:{INK};padding:0',[('floaty',0,{'d':1.4,'y':6})],4),
        E(330,560,340,56,'','pill',f'background:{INK};padding:0',[('floaty',0,{'d':1.4,'y':6})],4),
        E(50,260,380,240,'<div class="big" style="font-size:96px;color:#B45309;margin-top:30px">4.38.2</div>'
          '<div class="lb" style="font-size:44px;margin-top:10px">version hai</div>','card',f'border-color:{AM}',
          [('travelY',0,{'dist':34,'d':1.4})],6),
        card(570,260,380,240,'❓','pakka nahi','',GN,105,44,[('travelY',0,{'dist':-34,'d':1.4})]),
        E(295,125,90,90,'?','pill',f'background:{AM};font-size:54px;padding:14px 0;border-radius:50%',
          [('stamp',0.7,{}),('pulse',1.6,{})],9),
        E(875,125,90,90,'?','pill',f'background:{GN};font-size:54px;padding:14px 0;border-radius:50%',
          [('stamp',0.95,{}),('pulse',1.85,{})],9),
        pill(220,665,560,'tarazu barabar hai',TE,40,[('stamp',0.9,{}),('pulse',2.0,{})])])
    # 10 Mac + mobile safe ring
    S.append([card(50,130,420,420,'💻','Mac','',BL,220,48,[('slideL',0.15,{}),('floaty',0.9,{'d':1.4,'y':13})]),
        card(560,130,380,420,'📱','Mobile','',TE,220,48,[('slideR',0.4,{}),('floaty',1.1,{'d':1.55,'y':13})]),
        E(30,110,460,460,'','ringc',f'border:11px solid {GN}',[('pulse',1.0,{})],4),
        E(540,110,420,460,'','ringc',f'border:11px solid {GN}',[('pulse',1.25,{})],4),
        emoji(440,20,150,120,'👾',[('drop',1.4,{}),('shake',2.1,{})],8),
        pill(250,650,500,'ye dono safe bataye gaye ✓',GN,38,[('stamp',1.9,{}),('pulse',2.9,{})])])
    # 11 windows copy, small part red
    cells=[]
    for j in range(12):
        x=90+(j%4)*215; y=70+(j//4)*180; hot=(j==6)
        cells.append(E(x,y,185,150,'🪟' if hot else '✓','card',
                       f'border-color:{RD if hot else GN};font-size:64px;line-height:150px;color:{RD if hot else GN}',
                       [('pop',0.15+j*0.09,{}),('pulse' if hot else 'floaty',1.3,{'d':1.2,'y':8})],6))
    S.append(cells+[E(470,220,260,210,'','ringc',f'border:12px solid {RD}',[('shrink',1.0,{'to':0.86,'d':2.2})],8),
        pill(230,660,540,'khatra sirf kuch copy tak',RD,40,[('stamp',1.9,{}),('pulse',2.8,{})])])
    # 12 clock 2 minutes + magnifier version
    S.append([E(60,80,400,400,'<div class="hand2" style="height:140px;transform:rotate(24deg)"></div>','clockface','',[('pop',0.12,{})],4),
        E(60,80,400,400,'<div class="hand" data-hand="1" style="height:165px"></div>','abs','',[('handSpin',0.4,{})],6),
        card(540,110,400,300,'4.38.2','version dekho','',AM,92,42,[('pop',0.6,{}),('floaty',1.3,{'d':1.3,'y':12})]),
        E(700,60,260,260,'','magring','',[('travelXY',1.0,{'x':-120,'y':120,'d':2.0})],9),
        E(900,280,130,30,'','maghandle','',[('travelXY',1.0,{'x':-120,'y':120,'d':2.0})],9),
        pill(240,600,520,'2 minute mein check karo',BL,40,[('stamp',2.0,{}),('pulse',2.7,{})])])
    # 13 settings gear tap, version slide
    S.append([phone(300,20,400,700,[('pop',0.12,{})],3,'Settings'),
        emoji(410,150,190,170,'⚙️',[('pop',0.6,{}),('spin',1.3,{'d':2.8})],8),
        E(430,330,140,140,'','ringc',f'border:10px solid {OR}',[('expandRing',1.5,{})],8),
        bubble(350,500,300,'version 4.38.2',40,[('rise',1.8,{}),('pulse',2.6,{})]),
        pill(40,320,240,'Settings',PU,40,[('stamp',0.9,{}),('pulse',1.7,{})]),
        pill(730,320,240,'About',TE,40,[('stamp',1.2,{}),('pulse',2.0,{})])])
    # 14 version big stop hand freeze
    S.append([E(110,90,780,270,'4.38.2','big',f'font-size:220px;color:{RD};background:#FFF;border:6px solid {RD};border-radius:36px;box-shadow:0 20px 44px rgba(220,38,38,.25)',[('grow',0.2,{'to':1.08,'d':2.2})],5),
        emoji(605,395,350,290,'✋',[('stamp',1.2,{}),('sway',2.0,{'d':0.55,'r':9})],8),
        pill(120,520,420,'wahin ruk jao!',RD,46,[('stamp',1.8,{}),('pulse',2.5,{})])])
    # 15 patch plate new slide shine
    S.append([E(140,110,720,240,'4.38.2','big',f'font-size:200px;color:#78716C;background:#E7E5E4;border:6px solid #A8A29E;border-radius:36px',[('pop',0.15,{}),('shrink',1.2,{'to':0.9,'d':2.0})],4),
        E(140,375,720,240,'4.39.1','big',f'font-size:200px;color:#FFF;background:{GN};border:6px solid #14532D;border-radius:36px;box-shadow:0 22px 48px rgba(22,163,74,.4)',[('slideR',0.9,{}),('pulse',1.9,{})],7),
        E(180,375,90,240,'','flash','opacity:.55;transform:skewX(-18deg)',[('travelX',1.9,{'dist':600,'d':1.6})],9),
        pill(260,650,480,'naya patch aa gaya ✓',GN,42,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 16 scanner bug caught
    S.append([E(110,70,780,500,'','card','border-color:#0284C7',[('pop',0.12,{})],3),
        emoji(400,210,220,190,'🐛',[('pop',0.7,{}),('shake',1.8,{})],6),
        E(90,150,820,26,'','scanbar','',[('scanY',0.7,{'dist':360,'d':1.8})],8),
        E(360,170,290,290,'','ringc',f'border:12px solid {RD}',[('shrink',1.6,{'to':0.84,'d':2.0})],9),
        pill(270,650,460,'keeda pakda gaya!',RD,42,[('stamp',1.9,{}),('pulse',3.0,{})])])
    # 17 bell alert card
    S.append([emoji(90,90,380,320,'🔔',[('pop',0.12,{}),('ring',0.9,{})],7),
        E(60,60,440,440,'','ringc',f'border:10px solid {AM}',[('expandRing',1.1,{})],4),
        bubble(520,150,420,'Patch ne bata diya! 📢',42,[('pop',1.0,{}),('floaty',1.8,{'d':1.2,'y':11})]),
        bubble(520,330,420,'gadbad mili hai',42,[('pop',1.5,{}),('floaty',2.3,{'d':1.35,'y':11})],7,RD),
        pill(250,640,500,'patch khud batata hai',AM,42,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 18 mess pulled into the dustbin, clean screen
    S.append([E(70,90,560,440,'<div class="ic" style="font-size:200px;width:250px;margin:70px auto 0">✉️</div><div class="lb" style="font-size:44px;color:#16A34A">saaf screen ✓</div>',
                 'card','border-color:#16A34A',[('pop',0.15,{}),('pulse',1.2,{})],4),
        emoji(600,175,175,150,'🐛',[('pop',0.8,{}),('pull',1.6,{'x':130,'y':270,'to':0.35,'d':1.7})],9),
        emoji(700,430,250,220,'🗑️',[('rise',0.6,{}),('sway',1.5,{'d':0.9,'r':8})],7),
        pill(165,685,480,'gadbad hata di gayi ✓',GN,42,[('stamp',1.4,{}),('pulse',3.5,{})])])
    # 19 browser official type download tick
    S.append([E(70,60,860,480,'<div style="height:84px;background:#E0F2FE;border-radius:24px 24px 0 0"></div>','card','border-color:#0284C7;overflow:hidden;padding:0',[('pop',0.12,{})],3),
        E(120,82,560,60,'mailbird.com','lb','font-size:44px;text-align:left;color:#0369A1;overflow:hidden;white-space:nowrap',[('typew',0.7,{'w':560})],7),
        emoji(410,190,200,170,'⬇️',[('drop',1.5,{}),('bounce',2.3,{'d':0.65,'y':28})],8),
        emoji(660,200,180,150,'✅',[('stamp',2.0,{}),('pulse',2.8,{})],8),
        pill(230,640,540,'official jagah se update',GN,42,[('stamp',1.9,{}),('pulse',3.2,{})])])
    # 20 unknown door cross slam shut
    S.append([E(300,50,400,560,'<div class="ic" style="font-size:170px;margin-top:90px">🚪</div><div class="lb" style="font-size:42px">anjaan site</div>',
                 'door','border-color:#44403C;background:linear-gradient(180deg,#E7E5E4,#D6D3D1)',[('rise',0.12,{}),('doorOpen',2.2,{'r':38})],5),
        E(220,300,560,38,'','crossbar','transform:rotate(26deg)',[('drawC',1.2,{})],9),
        E(220,300,560,38,'','crossbar','transform:rotate(-26deg)',[('drawC',1.55,{})],9),
        pill(250,680,500,'yeh raasta band hai!',RD,42,[('stamp',1.9,{}),('pulse',2.9,{})])])
    # 21 security scan ring, folders green
    S.append(laptop(190,110,620,430,[('rise',0.12,{})])+
        [E(150,70,700,520,'','ringc',f'border:11px dashed {TE}',[('spin',0.8,{'d':6.0})],4),
         card(280,190,200,210,'📁','✓','',GN,100,44,[('pop',0.9,{}),('pulse',1.7,{})],7),
         card(520,190,200,210,'📁','✓','',GN,100,44,[('pop',1.3,{}),('pulse',2.1,{})],7),
         card(400,400,200,180,'🛡️','','',TE,110,40,[('pop',1.7,{}),('pulse',2.5,{})],7),
         pill(240,680,520,'poora security scan chalao',TE,40,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 22 strange mail lifted and shining
    S.append([bubble(110,70,780,'✉️ aam mail',40,[('slideL',0.2,{}),('dim',1.4,{})]),
        bubble(90,250,710,'✉️ ajeeb mail aaya?',42,[('pop',0.7,{}),('liftGlow',1.5,{})],8,RD),
        bubble(110,450,780,'✉️ aam mail',40,[('slideL',0.45,{}),('dim',1.65,{})]),
        emoji(830,225,145,130,'⚠️',[('stamp',1.9,{}),('pulse',2.6,{})],9),
        pill(240,650,520,'ajeeb harkat halke mein nahi',RD,38,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 23 clean device password (two phones)
    S.append([phone(50,90,340,560,[('slideL',0.12,{}),('dim',1.0,{})],3,'purana'),
        phone(610,60,340,600,[('slideR',0.45,{})],3,'saaf device'),
        emoji(690,240,190,160,'🔑',[('pop',1.0,{}),('spin',1.8,{'d':2.6})],8),
        emoji(410,300,210,180,'🔒',[('stamp',1.7,{}),('pulse',2.5,{})],8),
        pill(250,688,500,'naya password lagao',GN,42,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 24 email accounts joined in the middle
    S.append([card(340,250,320,300,'✉️','email khata','',OR,150,42,[('pop',0.15,{}),('pulse',0.95,{})],7),
        card(40,40,260,240,'🏦','bank','',BL,110,40,[('pop',0.7,{}),('floaty',1.4,{'d':1.2,'y':11})]),
        card(700,40,260,240,'📷','photo','',PK,110,40,[('pop',0.95,{}),('floaty',1.65,{'d':1.35,'y':11})]),
        card(40,520,260,240,'🛒','shopping','',TE,110,40,[('pop',1.2,{}),('floaty',1.9,{'d':1.5,'y':11})]),
        card(700,520,260,240,'💼','kaam','',PU,110,40,[('pop',1.45,{}),('floaty',2.15,{'d':1.65,'y':11})]),
        E(290,300,90,9,'','line dash','transform:rotate(-32deg)',[('draw',1.3,{})],4),
        E(620,300,90,9,'','line dash','transform:rotate(32deg)',[('draw',1.5,{})],4),
        E(290,480,90,9,'','line dash','transform:rotate(32deg)',[('draw',1.7,{})],4),
        E(620,480,90,9,'','line dash','transform:rotate(-32deg)',[('draw',1.9,{})],4)])
    # 25 checklist plate tick
    S.append([E(110,50,780,560,'','card','border-color:#16A34A',[('pop',0.12,{})],3)]+
        checklist(190,110,620,['version dekho','patch karo','scan chalao'],0.7)+
        [pill(240,680,520,'ye aadat bana lo ✓',GN,42,[('stamp',1.9,{}),('pulse',3.2,{})])])
    # 26 calendar flipped, today circled, update arrow
    S.append([E(220,50,560,520,'<div class="calhead" style="background:#EA580C;font-size:58px;padding:16px 0">AAJ</div>'
          +''.join(f'<div class="gridcell" style="position:absolute;left:{52+(j%5)*96}px;top:{140+(j//5)*110}px;width:76px;height:86px;{"background:#FDE047" if j==7 else ""}"></div>' for j in range(15)),
          'card','overflow:hidden;padding:0',[('pop',0.15,{}),('flipX',0.9,{'d':2.2})]),
        E(430,240,150,150,'','ringc',f'border:11px solid {RD}',[('shrink',1.6,{'to':0.85,'d':1.8})],8),
        emoji(790,90,180,160,'⬇️',[('drop',1.4,{}),('bounce',2.2,{'d':0.65,'y':28})],8),
        pill(240,660,520,'update usi din kar lo',OR,42,[('stamp',1.9,{}),('pulse',3.1,{})])])
    # 27 play button video cards spinning
    S.append([E(350,120,300,300,'▶','pill',f'background:{RD};font-size:190px;padding:78px 0;border-radius:50%',[('pop',0.15,{}),('pulse',0.95,{})],7),
        card(20,80,240,200,'🎬','long video','',BL,90,36,[('pop',0.7,{}),('travelXY',1.4,{'x':40,'y':80,'d':2.2})]),
        card(740,80,240,200,'🎬','long video','',PU,90,36,[('pop',0.95,{}),('travelXY',1.65,{'x':-40,'y':80,'d':2.2})]),
        card(60,500,240,195,'🎬','long video','',TE,90,36,[('pop',1.2,{}),('travelY',1.9,{'dist':-45,'d':2.0})]),
        pill(400,650,440,'@AIVIDARKNET',RD,44,[('stamp',1.9,{}),('pulse',3.0,{})])])
    # 28 shield stars rising
    S.append([emoji(300,80,400,330,'🛡️',[('pop',0.12,{}),('pulse',0.9,{}),('floaty',0.9,{'d':1.6,'y':15})]),
        emoji(120,420,130,110,'⭐',[('pop',0.8,{}),('travelY',1.5,{'dist':-260,'d':2.4})],7),
        emoji(760,420,130,110,'⭐',[('pop',1.05,{}),('travelY',1.75,{'dist':-260,'d':2.4})],7),
        emoji(85,575,125,105,'⭐',[('pop',1.3,{}),('travelY',2.0,{'dist':-85,'d':2.2})],7),
        pill(340,685,460,'milte hain phir ✓',GN,42,[('stamp',1.9,{}),('pulse',2.9,{})])])
    return S

MB_KINDS=['mb-download-malware','mb-official-badges','mb-inbox-slide','mb-version-plate','mb-installer-keeda','mb-do-raaste','mb-gift-saaya','mb-user-stamp','mb-tarazu','mb-mac-mobile-ring','mb-windows-hissa','mb-ghadi-magnifier','mb-settings-gear','mb-version-stop','mb-patch-plate','mb-scanner-pakda','mb-ghanti-alert','mb-gadbad-trash','mb-browser-type','mb-anjaan-darwaza','mb-security-scan','mb-ajeeb-mail','mb-saaf-password','mb-email-khate','mb-checklist-aadat','mb-calendar-aaj','mb-play-orbit','mb-shield-sitare']

# ---------------- animation JS ----------------
def anim_js(eid, anims, st, dur):
    out=[]
    for typ, delay, p in anims:
        t = st + delay
        d = p.get('d', 1.0)
        if typ=='pop': out.append(f'tl.fromTo("#{eid}",{{scale:.45,opacity:0,rotate:-5}},{{scale:1,opacity:1,rotate:0,duration:.55,ease:"back.out(1.8)"}},{t:.2f});')
        elif typ=='stamp': out.append(f'tl.fromTo("#{eid}",{{scale:2.3,opacity:0,rotate:{p.get("r",-7)}}},{{scale:1,opacity:1,rotate:{p.get("r",-3)},duration:.38,ease:"power4.in"}},{t:.2f});')
        elif typ=='slideL': out.append(f'tl.fromTo("#{eid}",{{x:-320,opacity:0}},{{x:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='slideR': out.append(f'tl.fromTo("#{eid}",{{x:320,opacity:0}},{{x:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='rise': out.append(f'tl.fromTo("#{eid}",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.65,ease:"power3.out"}},{t:.2f});')
        elif typ=='drop': out.append(f'tl.fromTo("#{eid}",{{y:-340,opacity:0,rotate:-10}},{{y:0,opacity:1,rotate:0,duration:.7,ease:"bounce.out"}},{t:.2f});')
        elif typ=='pulse': out.append(f'tl.to("#{eid}",{{scale:1.09,duration:.62,yoyo:true,repeat:12,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='floaty': out.append(f'tl.to("#{eid}",{{y:-{p.get("y",14)},duration:{d},yoyo:true,repeat:12,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='bounce': out.append(f'tl.to("#{eid}",{{y:-{p.get("y",28)},duration:{d},yoyo:true,repeat:14,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='sway': out.append(f'tl.to("#{eid}",{{rotate:{p.get("r",10)},duration:{d},yoyo:true,repeat:14,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='ring': out.append(f'tl.to("#{eid}",{{rotate:11,duration:.17,yoyo:true,repeat:26,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='shake': out.append(f'tl.to("#{eid}",{{x:13,duration:.11,yoyo:true,repeat:30,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='spin': out.append(f'tl.to("#{eid}",{{rotate:360,duration:{d},repeat:6,ease:"none"}},{t:.2f});')
        elif typ=='spinRev': out.append(f'tl.to("#{eid}",{{rotate:-360,duration:{d},repeat:4,ease:"none"}},{t:.2f});')
        elif typ=='blink': out.append(f'tl.to("#{eid}",{{scaleY:.12,duration:.42,yoyo:true,repeat:16,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelX':
            rep = 0 if p.get('once') else 5
            yoyo = 'false' if p.get('once') else 'true'
            out.append(f'tl.to("#{eid}",{{x:{p["dist"]},duration:{d},yoyo:{yoyo},repeat:{rep},ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelY': out.append(f'tl.to("#{eid}",{{y:{p["dist"]},duration:{d},yoyo:true,repeat:7,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='travelXY': out.append(f'tl.to("#{eid}",{{x:{p["x"]},y:{p["y"]},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='fall': out.append(f'tl.fromTo("#{eid}",{{y:-70,opacity:1}},{{y:{p["dist"]},opacity:1,duration:{d},repeat:4,ease:"power1.in"}},{t:.2f});')
        elif typ=='draw': out.append(f'tl.fromTo("#{eid}",{{scaleX:0}},{{scaleX:1,duration:1.05,ease:"power2.out"}},{t:.2f});')
        elif typ=='drawY': out.append(f'tl.fromTo("#{eid}",{{scaleY:0}},{{scaleY:1,duration:1.05,ease:"power2.out"}},{t:.2f});')
        elif typ=='drawC': out.append(f'tl.fromTo("#{eid}",{{scaleX:0,opacity:1}},{{scaleX:1,opacity:1,duration:.5,ease:"power4.in"}},{t:.2f});')
        elif typ=='grow': out.append(f'tl.to("#{eid}",{{scale:{p.get("to",1.15)},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='shrink': out.append(f'tl.to("#{eid}",{{scale:{p.get("to",0.82)},duration:{d},yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flipY': out.append(f'tl.fromTo("#{eid}",{{rotateY:-27}},{{rotateY:27,duration:{d/2},yoyo:true,repeat:9,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flipX': out.append(f'tl.fromTo("#{eid}",{{rotateX:-19}},{{rotateX:19,duration:{d/2},yoyo:true,repeat:9,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='doorOpen': out.append(f'tl.to("#{eid}",{{rotateY:{p.get("r",-56)},duration:1.0,yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='expandRing': out.append(f'tl.fromTo("#{eid}",{{scale:.55,opacity:.95}},{{scale:1.22,opacity:.15,duration:1.25,repeat:6,ease:"power1.out"}},{t:.2f});')
        elif typ=='scanY': out.append(f'tl.to("#{eid}",{{y:{p["dist"]},duration:{d},yoyo:true,repeat:7,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='flash': out.append(f'tl.fromTo("#{eid}",{{opacity:0}},{{opacity:.92,duration:.16,yoyo:true,repeat:7,ease:"power1.inOut"}},{t:.2f});')
        elif typ=='dim': out.append(f'tl.to("#{eid}",{{opacity:.38,scale:.96,duration:.8,ease:"power2.out"}},{t:.2f});')
        elif typ=='liftGlow': out.append(f'tl.to("#{eid}",{{y:-34,scale:1.06,duration:.8,yoyo:true,repeat:7,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='lid': out.append(f'tl.to("#{eid}",{{y:-110,x:-70,rotate:-17,duration:.9,yoyo:true,repeat:5,ease:"sine.inOut"}},{t:.2f});')
        elif typ=='pull': out.append(f'tl.to("#{eid}",{{x:{p["x"]},y:{p["y"]},scale:{p["to"]},rotate:24,duration:{d},yoyo:true,repeat:3,ease:"power2.inOut"}},{t:.2f});')
        elif typ=='typew': out.append(f'tl.fromTo("#{eid}",{{width:0}},{{width:{p["w"]},duration:1.5,ease:"steps(14)"}},{t:.2f});')
        elif typ=='handSpin': out.append(f'tl.to("#{eid} .hand",{{rotate:330,duration:{max(dur-delay,1):.2f},ease:"none"}},{t:.2f});')
        elif typ=='counter':
            out.append(f'const {eid}c={{v:{p["from"]}}};tl.to({eid}c,{{v:{p["to"]},duration:{max(dur-delay-0.3,0.8):.2f},ease:"power2.out",onUpdate:()=>{{document.getElementById("{eid}").textContent=Math.round({eid}c.v)+"{p.get("suffix","")}";}}}},{t:.2f});')
        else: raise ValueError(typ)
    # if the meter/track fill is inside
    return out

def build(dirname, topic, scene_specs, kinds):
    d = os.path.join(BASE, dirname)
    scenes = json.load(open(os.path.join(d,'scenes.json')))
    timings = json.load(open(os.path.join(d,'timings.json')))
    starts, ends, durs, total = timings['starts'], timings['ends'], timings['durs'], timings['total']
    assert len(scenes)==len(scene_specs)==len(kinds)==28, (len(scenes),len(scene_specs),len(kinds))
    sections=[]; js=[f'window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});'
                     f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);']
    for i,(sc,spec) in enumerate(zip(scenes,scene_specs)):
        st,en,dur = starts[i],ends[i],durs[i]
        title=sc['title']
        tfs = 122 if len(title)<=13 else (102 if len(title)<=19 else (86 if len(title)<=25 else 74))
        cap=sc['cap']; caplen=len(sc['subtitle'])
        cfs = 46 if caplen<=52 else (42 if caplen<=72 else 38)
        els=[backdrop(i)]+dots(i)+spec
        html_els=[]
        for j,e in enumerate(els):
            eid=f's{i+1}e{j}'
            html_els.append(f'<div class="abs {e["cls"]}" id="{eid}" style="left:{e["x"]}px;top:{e["y"]}px;width:{e["w"]}px;height:{e["h"]}px;z-index:{e["z"]};{e["style"]}">{e["inner"]}</div>')
            js += anim_js(eid, e['anims'], st, dur)
            if 'data-fill' in e['inner']:
                frac=float(e['inner'].split('data-fill="')[1].split('"')[0])
                js.append(f'tl.fromTo("#{eid} .mfill",{{scaleX:0}},{{scaleX:{frac},duration:{max(dur-1.0,1.2):.2f},ease:"power2.out"}},{st+0.85:.2f});')
                js.append(f'tl.to("#{eid} .mfill",{{scaleX:{frac*0.9:.3f},duration:.7,yoyo:true,repeat:6,ease:"sine.inOut"}},{st+dur-0.6:.2f});')
        sections.append(
            f'<section class="scene clip" id="sc{i+1}" data-start="{st:.2f}" data-duration="{en-st:.2f}" data-track-index="0">'
            f'<div class="title" id="title{i+1}" style="font-size:{tfs}px">{H.escape(title)}</div>'
            f'<div class="visual">{"".join(html_els)}</div>'
            f'<div class="caption" id="cap{i+1}"><span style="font-size:{cfs}px">{cap}</span></div></section>')
        js.append(f'tl.fromTo("#title{i+1}",{{scale:1.55,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power4.out"}},{st+0.05:.2f});')
        js.append(f'tl.fromTo("#cap{i+1}",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"back.out(1.8)"}},{st+0.1:.2f});')
        js.append(f'tl.to("#cap{i+1}",{{opacity:0,duration:.25}},{st+dur+0.08:.2f});')
    js.append('window.__timelines["main"]=tl;')
    deco=''.join(f'<div class="dbar" style="height:{70+(j*53)%190}px;background:{[OR,AM,SK,GN,PK,PU][j%6]}"></div>' for j in range(18))
    html=f"""<!doctype html><html lang="hi" data-resolution="portrait"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, height=1920"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>{CSS}</style></head><body>
<div id="root" data-style="cream" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1080" data-height="1920">
<div id="deco">{deco}</div><div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{topic}</div>
{''.join(sections)}</div>
<script>{''.join(js)}</script></body></html>"""
    assert 'CYBER SECURITY • HINDI MEIN' not in html and 'HINDI MEIN' not in html
    assert 'vlabel' not in html
    open(os.path.join(d,'index.html'),'w').write(html)
    json.dump(kinds, open(os.path.join(d,'kinds.json'),'w'), indent=1)
    for sc,k in zip(scenes,kinds): sc['kind']=k
    json.dump(scenes, open(os.path.join(d,'scenes.json'),'w'), ensure_ascii=False, indent=1)
    print(dirname,'built total',round(total,2),'html KB',len(html)//1024)

if __name__=='__main__':
    build('telegram-valleyrat-short','ORDER SCAM',telegram_scenes(),TG_KINDS)
    build('mailbird-short','MAILBIRD ALERT',mailbird_scenes(),MB_KINDS)
