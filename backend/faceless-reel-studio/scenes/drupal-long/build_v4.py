# -*- coding: utf-8 -*-
"""Drupal Long v4 — a separate animated SVG graphic for every scene, from plan_visual.
Style 2 Dark Neon, Voice 1 audio unchanged (final.m4a), never a footer.
Animation: word-related movement in every scene that runs from 45% to 85%."""
import json, html as H

SC = json.load(open('scenes.json')); TM = json.load(open('timings.json'))
CY='#38BDF8'; RD='#EF4444'; YL='#FDE047'; GN='#22C55E'; OR='#FB923C'; PU='#A78BFA'; WH='#F8FAFC'; DM='#0B1120'

def tw(sel, frm, to, at, dur, ease='power3.out', extra=''):
    return ('fromTo', sel, frm, to, at, dur, ease, extra)
def tto(sel, to, at, dur, ease='sine.inOut', extra=''):
    return ('to', sel, None, to, at, dur, ease, extra)

# ---------- SVG primitives (viewBox 0 0 1800 452) ----------
def txt(x,y,s,size=36,c=WH,cls='',anchor='middle',weight='SansB',extra=''):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-family="{weight}" class="{cls}" {extra}>{H.escape(s)}</text>'
def rect(x,y,w,h,c,cls='',rx=18,fill=None,sw=4,op=1,extra=''):
    if fill is None:
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="{sw}" opacity="{op}" class="{cls}" {extra}/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}" opacity="{op}" class="{cls}" {extra}/>'
def circ(cx,cy,r,c,cls='',fill=None,sw=4,op=1):
    if fill is None:
        return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="{sw}" opacity="{op}" class="{cls}"/>'
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}" opacity="{op}" class="{cls}"/>'
def line(x1,y1,x2,y2,c,cls='',sw=5,dash='',op=1):
    d=f'stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {d} opacity="{op}" class="{cls}"/>'
def path(d,c,cls='',sw=6,fill='none',dash='',op=1):
    da=f'stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {da} opacity="{op}" class="{cls}"/>'
def grp(cls, inner, extra=''):
    return f'<g class="{cls}" {extra}>{inner}</g>'
def win(x,y,w,h,c,label='',cls='',labelc=None):
    s = rect(x,y,w,h,c,rx=20)
    s += f'<line x1="{x}" y1="{y+52}" x2="{x+w}" y2="{y+52}" stroke="{c}" stroke-width="3" opacity=".7"/>'
    for i,col in enumerate([RD,YL,GN]):
        s += f'<circle cx="{x+30+i*34}" cy="{y+27}" r="10" fill="{col}"/>'
    if label: s += txt(x+w/2+(46 if w<420 else 0), y+40, label, 30, labelc or c)
    return grp(cls, s)
def datacard(x,y,w,h,c,label,cls='',icon='▤'):
    s = rect(x,y,w,h,c,rx=16)
    s += txt(x+w/2, y+h*0.42, icon, int(min(54,h*0.36)), c)
    s += txt(x+w/2, y+h-16, label, 27 if h<150 else 29, WH)
    return grp(cls, s)
def badge(x,y,s,c,cls='late',size=32):
    w = 44 + len(s)*size*0.62
    return grp(cls, rect(x-w/2,y-42,w,62,c,rx=31,fill='rgba(2,6,23,.92)') + txt(x,y,s,size,c))
def checkbadge(cx,cy,r,c=GN,cls='pop',mark='✓'):
    return grp(cls, circ(cx,cy,r,c,fill='rgba(2,6,23,.92)',sw=5) + txt(cx,cy+r*0.42,mark,int(r*1.15),c))
def shield(cx,cy,s,c,cls='hero'):
    d=f'M{cx} {cy-s} L{cx+s*0.85} {cy-s*0.62} L{cx+s*0.85} {cy+s*0.25} Q{cx+s*0.85} {cy+s*0.85} {cx} {cy+s} Q{cx-s*0.85} {cy+s*0.85} {cx-s*0.85} {cy+s*0.25} L{cx-s*0.85} {cy-s*0.62} Z'
    return grp(cls, path(d,c,sw=6,fill='rgba(2,6,23,.85)'))
def lock(cx,cy,s,c,cls='hero',open_=False):
    sh = f'M{cx-s*0.42} {cy-s*0.18} L{cx-s*0.42} {cy-s*0.62} Q{cx-s*0.42} {cy-s} {cx} {cy-s} Q{cx+s*0.42} {cy-s} {cx+s*0.42} {cy-s*0.62}' + ('' if open_ else f' L{cx+s*0.42} {cy-s*0.18}')
    return grp(cls, path(sh,c,sw=11) + rect(cx-s*0.62,cy-s*0.22,s*1.24,s*1.05,c,rx=16,fill='rgba(2,6,23,.92)',sw=5)
               + circ(cx,cy+s*0.22,s*0.17,c,fill=c,sw=0) + line(cx,cy+s*0.3,cx,cy+s*0.55,c,sw=9))
def keyicon(cx,cy,s,c,cls='hero',flip=1):
    return grp(cls, circ(cx-flip*s*0.55,cy,s*0.42,c,sw=11,fill='none')
               + line(cx-flip*s*0.2,cy,cx+flip*s*0.85,cy,c,sw=11)
               + line(cx+flip*s*0.55,cy,cx+flip*s*0.55,cy+s*0.42,c,sw=10)
               + line(cx+flip*s*0.85,cy,cx+flip*s*0.85,cy+s*0.5,c,sw=10))
def person(cx,cy,s,c,cls='',mask=False):
    s_ = circ(cx,cy-s*0.62,s*0.34,c,sw=5,fill='rgba(2,6,23,.9)')
    s_ += path(f'M{cx-s*0.55} {cy+s} Q{cx-s*0.55} {cy-s*0.05} {cx} {cy-s*0.05} Q{cx+s*0.55} {cy-s*0.05} {cx+s*0.55} {cy+s}',c,sw=6,fill='rgba(2,6,23,.9)')
    if mask: s_ += rect(cx-s*0.34,cy-s*0.78,s*0.68,s*0.3,RD,rx=14,fill=RD,sw=0)
    return grp(cls, s_)
def door(x,y,w,h,c,cls='doorwrap',leaf='doorleaf',label=''):
    s = rect(x-16,y-16,w+32,h+16,c,rx=14,fill='none',sw=6)
    s += grp(leaf, rect(x,y,w,h,c,rx=8,fill='rgba(11,17,32,.96)',sw=4)
             + circ(x+w-44,y+h/2,15,YL,fill=YL,sw=0)
             + rect(x+34,y+34,w-68,h*0.34,c,rx=10,fill='none',sw=3,op=.65)
             + rect(x+34,y+h*0.52,w-68,h*0.34,c,rx=10,fill='none',sw=3,op=.65))
    if label: s += txt(x+w/2,y-34,label,32,c)
    return grp(cls,s)
def packet(x,y,c=YL,cls='pkt',s=1):
    return grp(cls, rect(x-34*s,y-24*s,68*s,48*s,c,rx=10,fill='rgba(2,6,23,.95)',sw=4)
               + path(f'M{x-34*s} {y-24*s} L{x} {y+8*s} L{x+34*s} {y-24*s}',c,sw=4))
def checklist(x,y,w,items,cls='rows',rowh=86,c=CY):
    s=''
    for i,(lab,st) in enumerate(items):
        yy=y+i*rowh
        col = GN if st=='ok' else (RD if st=='bad' else YL)
        mark = '✓' if st=='ok' else ('✕' if st=='bad' else '?')
        s += grp(f'row row{i}', rect(x,yy,w,rowh-18,c,rx=16)
                 + rect(x+22,yy+14,42,42,col,rx=10,fill='none',sw=4)
                 + txt(x+43,yy+50,mark,36,col,cls='tick')
                 + txt(x+92,yy+52,lab,34,WH,anchor='start'))
    return grp(cls,s)
def terminal(x,y,w,h,lines_,cls='term',c=CY,lc='#7DD3FC'):
    s = rect(x,y,w,h,c,rx=18,fill='rgba(2,6,23,.94)',sw=4)
    s += f'<line x1="{x}" y1="{y+48}" x2="{x+w}" y2="{y+48}" stroke="{c}" stroke-width="3" opacity=".7"/>'
    for i,col in enumerate([RD,YL,GN]): s += f'<circle cx="{x+28+i*32}" cy="{y+25}" r="9" fill="{col}"/>'
    inner=''
    for i,(t,col) in enumerate(lines_):
        inner += txt(x+34,y+96+i*46,t,29,col or lc,anchor='start',weight='monospace',cls=f'tline tl{i}')
    s += grp('tscroll', inner)
    return grp(cls,s)
def calendar(x,y,w,h,c,cls='',day=''):
    s = rect(x,y,w,h,c,rx=18)
    s += f'<line x1="{x}" y1="{y+56}" x2="{x+w}" y2="{y+56}" stroke="{c}" stroke-width="4"/>'
    s += line(x+w*0.28,y-18,x+w*0.28,y+18,c,sw=9)+line(x+w*0.72,y-18,x+w*0.72,y+18,c,sw=9)
    for r in range(3):
        for cc in range(4):
            s += circ(x+44+cc*(w-88)/3, y+96+r*(h-130)/2.4, 11, c, fill=c, sw=0, op=.75)
    if day: s += txt(x+w/2,y+h/2+34,day,74,YL)
    return grp(cls,s)
def clock(cx,cy,r,c,cls='clock'):
    s = circ(cx,cy,r,c,sw=7,fill='rgba(2,6,23,.92)')
    for a in range(0,360,30):
        import math; x1=cx+(r-20)*math.sin(math.radians(a)); y1=cy-(r-20)*math.cos(math.radians(a))
        x2=cx+(r-6)*math.sin(math.radians(a)); y2=cy-(r-6)*math.cos(math.radians(a))
        s += line(x1,y1,x2,y2,c,sw=5)
    s += grp('hand', line(cx,cy,cx,cy-r+34,YL,sw=10))
    s += grp('hand2', line(cx,cy,cx+r*0.55,cy,c,sw=8))
    s += circ(cx,cy,13,YL,fill=YL,sw=0)
    return grp(cls,s)
def magnifier(cx,cy,r,cls='mag',c=YL):
    return grp(cls, circ(cx,cy,r,c,sw=10,fill='rgba(56,189,248,.10)')
               + line(cx+r*0.72,cy+r*0.72,cx+r*1.45,cy+r*1.45,c,sw=16))
def phone(x,y,w,h,c,label='',cls=''):
    s = rect(x,y,w,h,c,rx=30,sw=5)
    s += line(x+w*0.35,y+h-26,x+w*0.65,y+h-26,c,sw=6)
    if label: s += txt(x+w/2,y+h/2,label,32,WH)
    return grp(cls,s)
def arrow(x,y,c,cls='arr',s=1,flip=1):
    return grp(cls, path(f'M{x} {y} L{x+flip*90*s} {y} M{x+flip*58*s} {y-30*s} L{x+flip*94*s} {y} L{x+flip*58*s} {y+30*s}',c,sw=11))
def eye(cx,cy,w,c,cls='hero'):
    d=f'M{cx-w/2} {cy} Q{cx} {cy-w*0.42} {cx+w/2} {cy} Q{cx} {cy+w*0.42} {cx-w/2} {cy} Z'
    return grp(cls, path(d,c,sw=7,fill='rgba(2,6,23,.85)') + grp('iris', circ(cx,cy,w*0.17,c,sw=5,fill='rgba(2,6,23,.9)')+circ(cx,cy,w*0.07,YL,fill=YL,sw=0)))
def warntri(cx,cy,s,cls='warn',c=YL):
    d=f'M{cx} {cy-s} L{cx+s*0.95} {cy+s*0.75} L{cx-s*0.95} {cy+s*0.75} Z'
    return grp(cls, path(d,c,sw=7,fill='rgba(2,6,23,.9)')+txt(cx,cy+s*0.52,'!',int(s*1.05),c))
def vault(x,y,w,h,c,cls='vault'):
    s = rect(x,y,w,h,c,rx=24,sw=6)
    s += circ(x+w/2,y+h/2,h*0.30,c,sw=7,fill='none',cls='wheel')
    for a in range(0,360,60):
        import math; s += line(x+w/2,y+h/2,x+w/2+h*0.30*math.cos(math.radians(a)),y+h/2+h*0.30*math.sin(math.radians(a)),c,sw=7,cls='spoke')
    s += circ(x+w/2,y+h/2,16,YL,fill=YL,sw=0)
    return grp(cls,s)
def puzzle(x,y,s,c,cls='',label=''):
    d=(f'M{x} {y} h{s*0.36} q0 {-s*0.22} {s*0.14} {-s*0.22} q{s*0.14} 0 {s*0.14} {s*0.22} h{s*0.36} v{s} h{-s} Z')
    out = grp(cls, path(d,c,sw=5,fill='rgba(2,6,23,.9)'))
    if label: out += txt(x+s/2,y+s*0.62,label,30,WH)
    return out
def bell(cx,cy,s,c,cls='bell'):
    d=f'M{cx-s*0.6} {cy+s*0.55} Q{cx-s*0.6} {cy-s*0.7} {cx} {cy-s*0.7} Q{cx+s*0.6} {cy-s*0.7} {cx+s*0.6} {cy+s*0.55} Z'
    return grp(cls, path(d,c,sw=6,fill='rgba(2,6,23,.9)')+circ(cx,cy+s*0.82,s*0.17,c,fill=c,sw=0)
               + path(f'M{cx-s*1.05} {cy-s*0.5} Q{cx-s*1.3} {cy} {cx-s*1.05} {cy+s*0.5}',c,sw=6,cls='wave')
               + path(f'M{cx+s*1.05} {cy-s*0.5} Q{cx+s*1.3} {cy} {cx+s*1.05} {cy+s*0.5}',c,sw=6,cls='wave'))
def refresh(cx,cy,r,c,cls='spin'):
    import math
    pts=[]
    for a in range(-40,300,20):
        pts.append(f'{cx+r*math.cos(math.radians(a)):.0f},{cy+r*math.sin(math.radians(a)):.0f}')
    s = path('M'+' L'.join(pts),c,sw=13)
    ex,ey = cx+r*math.cos(math.radians(300)), cy+r*math.sin(math.radians(300))
    s += path(f'M{ex-6} {ey-52} L{ex+42} {ey+6} L{ex-48} {ey+22} Z',c,sw=4,fill=c)
    return grp(cls,s)

# ---------- compositions ----------
def c_vault_open(D):
    svg = vault(330,60,430,340,RD,'vault')
    svg += grp('vdoor', rect(760,60,60,340,RD,rx=16,fill='rgba(127,29,29,.55)',sw=4))
    cards=''
    for i,(lab,ic) in enumerate([('CUSTOMER','👤'),('ORDER','▤'),('REPORT','▦')]):
        cards += datacard(900+i*270,120+(i%2)*110,240,180,RD,lab,f'fly f{i}',ic if ic=='▤' or ic=='▦' else '◉')
    svg += cards
    svg += grp('nokey', keyicon(215,226,66,YL,'kic') + line(120,150,310,302,RD,sw=13))
    svg += badge(545,40,'KEY NAHI LAGI',RD,'late',30)
    tws=[tw('.vdoor',{ 'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.12,'transformOrigin':'0% 50%'},.1,D*.34,'power3.inOut'),
         tw('.wheel',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':240,'transformOrigin':'50% 50%'},0,D*.8,'power2.inOut')]
    for i in range(3):
        tws.append(tw(f'.f{i}',{'x':-420,'y':40,'opacity':0,'rotation':-8},{'x':0,'y':-26,'opacity':1,'rotation':3},D*(.18+i*.16),D*.5,'power3.out'))
    tws += [tw('.nokey',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.55,.45,'back.out(2)'),
            tto('.f0,.f1,.f2',{'y':-46,'rotation':-3},D*.78,D*.2,'sine.inOut','yoyo:true,repeat:1,stagger:.12')]
    return svg,tws

def c_login_untouched(D,mode='read'):
    svg = win(150,70,520,330,'#64748B','LOGIN','loginwin','#94A3B8')
    svg += grp('loginform', rect(220,150,380,58,'#64748B',rx=14,fill='none',sw=3)+txt(410,190,'username',28,'#94A3B8')
               + rect(220,232,380,58,'#64748B',rx=14,fill='none',sw=3)+txt(410,272,'••••••••',30,'#94A3B8')
               + rect(300,316,220,56,'#64748B',rx=28,fill='none',sw=3)+txt(410,354,'LOGIN',28,'#94A3B8'))
    svg += grp('folder', path('M880 150 h200 l50 60 h430 v220 h-680 Z',RD,sw=6,fill='rgba(2,6,23,.9)')
               + txt(1220,262,'PRIVATE DATA',40,RD))
    lines=''
    for i in range(3): lines += rect(950,292+i*40,540-i*110,20,RD,rx=10,fill=RD,sw=0,op=.55,cls=f'dline dl{i}')
    svg += grp('dlines',lines)
    svg += grp('cursor', path('M0 0 L0 74 L20 56 L34 92 L50 84 L36 50 L62 50 Z',YL,sw=4,fill=YL), 'transform="translate(760,120)"')
    svg += badge(410,34,'LOGIN CHHUA HI NAHI','#94A3B8','late',29)
    tws=[tw('.cursor',{'x':0,'y':0},{'x':330,'y':180},D*.08,D*.42,'power2.inOut'),
         tw('.cursor',{'x':330,'y':180},{'x':120,'y':250},D*.52,D*.4,'power2.inOut')]
    for i in range(3):
        tws.append(tw(f'.dl{i}',{'scaleX':0,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*(.3+i*.17),D*.3,'power2.out'))
    tws.append(tto('.folder',{'y':-14},D*.2,D*.75,'sine.inOut','yoyo:true,repeat:1'))
    return svg,tws

def c_clapper(D):
    svg = win(620,110,760,320,CY,'WEBSITE DASHBOARD','dash')
    bars=''
    for i,h in enumerate([90,150,70,190,120]):
        bars += rect(690+i*128,400-h,74,h,[CY,RD,YL,GN,PU][i],rx=10,fill=[CY,RD,YL,GN,PU][i],sw=0,op=.8,cls=f'bar b{i}')
    svg += grp('bars',bars)
    svg += grp('clap', rect(180,190,380,190,YL,rx=16,sw=6)
               + grp('claptop', rect(180,118,380,66,YL,rx=14,fill='rgba(2,6,23,.95)',sw=6)
                     + ''.join(f'<path d="M{215+i*62} 184 L{255+i*62} 118" stroke="{YL}" stroke-width="16"/>' for i in range(5)))
               + txt(370,292,'FILM?',42,YL)+txt(370,356,'NAHI!',42,RD))
    svg += warntri(1450,120,58,'warn a1')+warntri(1300,86,42,'warn a2',RD)
    svg += badge(1000,58,'ASAL ALERT',RD,'late',30)
    tws=[tw('.claptop',{'rotation':-26,'transformOrigin':'0% 100%'},{'rotation':0,'transformOrigin':'0% 100%'},D*.1,D*.3,'power4.in'),
         tw('.claptop',{'rotation':0,'transformOrigin':'0% 100%'},{'rotation':-14,'transformOrigin':'0% 100%'},D*.55,D*.35,'sine.inOut','yoyo:true,repeat:1')]
    for i in range(5):
        tws.append(tw(f'.b{i}',{'scaleY':.15,'transformOrigin':'50% 100%'},{'scaleY':1,'transformOrigin':'50% 100%'},D*(.15+i*.1),D*.45,'back.out(1.6)'))
    tws += [tw('.a1,.a2',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*.5,.4,'back.out(2.2)','stagger:.18'),
            tto('.a1,.a2',{'scale':.92},D*.72,D*.24,'sine.inOut','yoyo:true,repeat:1,stagger:.1')]
    return svg,tws

def c_blocks_windows(D,mode='many'):
    svg=''; tws=[]
    if mode=='many':
        labels=['SHOP','BLOG','NEWS','SCHOOL','HOTEL','AGENCY','STORE','PORTAL','STARTUP','MEDIA','CLINIC','COURSE']
        for i,lab in enumerate(labels):
            x=180+(i%4)*380; y=44+(i//4)*140
            svg += win(x,y,330,118,[CY,GN,PU,OR][i%4],lab,f'blk blk{i}')
            tws.append(tw(f'.blk{i}',{'y':170,'x':(i%2)*160-80,'opacity':0,'rotation':(i%3-1)*9},{'y':0,'x':0,'opacity':1,'rotation':0},D*(.04+i*.055),D*.42,'back.out(1.5)'))
        tws.append(tto('.blk1,.blk6,.blk10',{'y':-12},D*.74,D*.22,'sine.inOut','yoyo:true,repeat:1,stagger:.12'))
    elif mode=='grid':
        for i in range(12):
            x=180+(i%4)*380; y=44+(i//4)*140; bad=i in (5,9)
            svg += win(x,y,330,118,YL if bad else GN,'JSON:API?' if bad else 'SAFE',f'blk blk{i}',YL if bad else GN)
            tws.append(tw(f'.blk{i}',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*(.05+i*.05),D*.4,'back.out(1.7)'))
        tws.append(tto('.blk5,.blk9',{'scale':1.07,'transformOrigin':'50% 50%'},D*.68,D*.28,'sine.inOut','yoyo:true,repeat:1,stagger:.15'))
    else: # zoom one
        for i in range(6):
            x=120+i*128; svg += win(x,150,112,92,'#475569','',f'small sm{i}')
            tws.append(tw(f'.sm{i}',{'opacity':0,'y':60},{'opacity':.55,'y':0},D*(.04+i*.06),D*.35,'power2.out'))
        svg += win(980,60,640,340,RD,'JSON:API WALI SITE','bigwin')
        svg += grp('modglow', rect(1130,190,340,120,RD,rx=18,sw=6)+txt(1300,264,'JSON:API',44,RD))
        svg += magnifier(1300,250,150,'mag')
        tws += [tw('.bigwin',{'x':260,'opacity':0},{'x':0,'opacity':1},D*.18,D*.45,'power3.out'),
                tw('.mag',{'x':-200,'y':-80},{'x':70,'y':40},D*.3,D*.6,'sine.inOut','yoyo:true,repeat:1'),
                tto('.modglow',{'scale':1.06,'transformOrigin':'50% 50%'},D*.55,D*.4,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_crack(D,mode='crack'):
    svg = win(430,50,940,360,CY,'WEBSITE','sitewin')
    crack='M760 110 L850 180 L810 240 L920 300 L880 390 M850 180 L960 150 M810 240 L700 290'
    svg += path(crack,RD,'crackline',sw=8)
    if mode=='crack':
        svg += warntri(1420,150,66,'warn')+badge(900,34,'KAMZORI',RD,'late',32)
        tws=[tw('.crackline',{'strokeDasharray':900,'strokeDashoffset':900},{'strokeDashoffset':0},D*.08,D*.62,'power2.inOut'),
             tw('.warn',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*.45,.4,'back.out(2.2)'),
             tto('.warn',{'scale':.94,'rotation':-5,'transformOrigin':'50% 50%'},D*.68,D*.28,'sine.inOut','yoyo:true,repeat:1'),
             tto('.sitewin',{'x':7},D*.3,D*.55,'sine.inOut','yoyo:true,repeat:3')]
    elif mode=='patch':
        svg += grp('patch', rect(720,120,380,260,GN,rx=22,fill='rgba(2,6,23,.94)',sw=6)+txt(910,238,'FIX',64,GN)+txt(910,312,'PATCH',40,WH))
        svg += checkbadge(1330,140,62,GN,'pop')
        tws=[tw('.crackline',{'strokeDasharray':900,'strokeDashoffset':900},{'strokeDashoffset':0},0,D*.3,'power2.out'),
             tw('.patch',{'y':-330,'rotation':-10,'opacity':0},{'y':0,'rotation':0,'opacity':1},D*.3,D*.42,'back.out(1.4)'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.68,.45,'back.out(2.2)'),
             tto('.patch',{'scale':1.04,'transformOrigin':'50% 50%'},D*.78,D*.2,'sine.inOut','yoyo:true,repeat:1')]
    else: # bandage peel -> patch
        svg += grp('bandage', rect(640,190,560,110,OR,rx=55,fill='rgba(251,146,60,.28)',sw=5)+txt(920,262,'JUGAAD',42,OR))
        svg += grp('patch', rect(720,120,380,260,GN,rx=22,fill='rgba(2,6,23,.96)',sw=6)+txt(910,238,'UPDATE',56,GN)+txt(910,312,'ASLI ILAAJ',38,WH))
        svg += checkbadge(1330,140,62,GN,'pop')
        tws=[tw('.bandage',{'rotation':0,'transformOrigin':'0% 50%'},{'rotation':-38,'y':-190,'opacity':0,'transformOrigin':'0% 50%'},D*.34,D*.42,'power3.in'),
             tw('.patch',{'scale':.5,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.52,D*.4,'back.out(1.7)'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.78,.4,'back.out(2.2)')]
    return svg,tws

def c_banner(D):
    svg = win(480,150,840,280,CY,'DRUPAL SITE','sitewin')
    svg += grp('banner', rect(330,36,1140,104,RD,rx=20,fill='rgba(127,29,29,.92)',sw=5)
               + warntri(450,88,40,'btri',YL)+txt(960,106,'TEAM KI CHETAVNI',52,WH))
    svg += grp('pulse', circ(900,300,60,RD,fill='none',sw=6))
    svg += badge(900,428,'ASAL MEIN USE HO RAHA',RD,'late',30)
    tws=[tw('.banner',{'y':-190},{'y':0},D*.06,D*.4,'bounce.out'),
         tw('.pulse',{'scale':.4,'opacity':1,'transformOrigin':'50% 50%'},{'scale':2.6,'opacity':0,'transformOrigin':'50% 50%'},D*.4,D*.5,'power2.out','repeat:1'),
         tto('.btri',{'scale':1.18,'transformOrigin':'50% 50%'},D*.45,D*.45,'sine.inOut','yoyo:true,repeat:1'),
         tto('.sitewin',{'y':-10},D*.3,D*.6,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_probes(D,mode='probe'):
    svg = person(240,230,120,RD,'attacker',mask=True)+txt(240,408,'ATTACKER',32,RD)
    tws=[]
    for i in range(3):
        x=760+i*330; y=70+(i%2)*170
        svg += win(x,y,290,150,CY,f'SITE {i+1}',f'tgt tgt{i}')
        svg += line(380,230,x, y+75,RD,f'beam beam{i}',sw=6,dash='16 14')
        svg += circ(380,230,17,YL,f'probe pr{i}',fill=YL,sw=0)
        tws.append(tw(f'.beam{i}',{'strokeDashoffset':0},{'strokeDashoffset':-300},D*(.08+i*.2),D*.55,'none'))
        tws.append(tw(f'.pr{i}',{'x':0,'y':0,'opacity':1},{'x':x-380,'y':y+75-230,'opacity':1},D*(.1+i*.22),D*.34,'power2.inOut'))
        tws.append(tto(f'.tgt{i}',{'scale':1.06,'transformOrigin':'50% 50%'},D*(.42+i*.22),D*.16,'sine.inOut','yoyo:true,repeat:1'))
    if mode=='night':
        svg += grp('moon', circ(1620,80,52,YL,fill=YL,sw=0)+circ(1592,62,46,'#020617',fill='#020617',sw=0))
        svg += calendar(1180,250,250,180,PU,'cal','')
        tws += [tw('.cal',{'scaleX':1,'transformOrigin':'50% 50%'},{'scaleX':.15,'transformOrigin':'50% 50%'},D*.35,D*.28,'power2.inOut','yoyo:true,repeat:1'),
                tto('.moon',{'y':-16},D*.2,D*.7,'sine.inOut','yoyo:true,repeat:1')]
    tws.append(tto('.attacker',{'y':-16,'rotation':-3,'transformOrigin':'50% 50%'},D*.15,D*.8,'sine.inOut','yoyo:true,repeat:1'))
    return svg,tws

def c_idcard(D,mode='cve'):
    if mode=='cve':
        svg = grp('idcard', rect(330,60,1140,330,RD,rx=26,sw=6)
                   + txt(900,140,'SECURITY ID',38,'#FCA5A5')
                   + txt(900,248,'',72,WH,cls='typetext',weight='Cond')
                   + grp('bars',''.join(rect(560+i*44,300,20,56,WH,rx=4,fill=WH,sw=0,op=.85,cls=f'bb bb{i}') for i in range(16))))
        svg += grp('cursorbar', rect(0,0,10,74,YL,rx=5,fill=YL,sw=0), 'transform="translate(560,190)"')
        svg += badge(900,428,'NAAM YAAD RAKHO',RD,'late',30)
        tws=[('type','.typetext','CVE-2026-154269',D*.1,D*.62),
             tw('.cursorbar',{'x':0,'opacity':1},{'x':680,'opacity':1},D*.1,D*.62,'none'),
             tto('.cursorbar',{'opacity':0},D*.78,D*.18,'steps(1)','yoyo:true,repeat:1')]
        for i in range(16):
            tws.append(tw(f'.bb{i}',{'scaleY':.2,'transformOrigin':'50% 100%'},{'scaleY':1,'transformOrigin':'50% 100%'},D*(.2+i*.035),D*.3,'back.out(2)'))
        return svg,tws
    elif mode=='question':
        svg = grp('qcard', rect(300,50,1200,350,CY,rx=26,sw=5)+txt(900,128,'DEVELOPER SE LIKH KAR POOCHHO',40,CY))
        svg += checklist(430,160,940,[('VERSION KAUN SA?','q'),('JSON:API LAGA HAI?','q')],rowh=104)
        svg += grp('pencil', path('M0 120 L26 40 L110 -44 L146 -8 L62 76 Z',YL,sw=5,fill='rgba(253,224,71,.25)'), 'transform="translate(1330,240) rotate(12)"')
        tws=[]
        for i in range(2):
            tws.append(tw(f'.row{i}',{'x':-160,'opacity':0},{'x':0,'opacity':1},D*(.12+i*.24),D*.4,'back.out(1.5)'))
        tws += [tw('.pencil',{'x':0,'y':0,'rotation':0},{'x':-560,'y':-40,'rotation':-14},D*.3,D*.55,'sine.inOut','yoyo:true,repeat:1')]
        return svg,tws
    else: # expert handoff
        svg = person(330,240,125,CY,'asker')+txt(330,420,'TUM',32,CY)
        svg += person(1470,240,125,GN,'expert')+txt(1470,420,'EXPERT',32,GN)
        svg += grp('qcard', rect(640,130,520,210,YL,rx=22,sw=5)+txt(900,212,'?',92,YL)+txt(900,306,'KANOONI SALAH',34,WH))
        svg += arrow(520,235,YL,'arr1')+arrow(1180,235,GN,'arr2')
        tws=[tw('.qcard',{'x':-430,'y':30,'rotation':-7},{'x':330,'y':-16,'rotation':5},D*.14,D*.62,'power2.inOut'),
             tto('.expert',{'y':-18},D*.6,D*.35,'sine.inOut','yoyo:true,repeat:1'),
             tw('.arr1,.arr2',{'opacity':0,'x':-40},{'opacity':1,'x':30},D*.2,D*.6,'sine.inOut','yoyo:true,repeat:1,stagger:.2')]
        return svg,tws

def c_module(D,mode='pull'):
    svg = win(240,60,900,340,CY,'WEBSITE','sitewin')
    tws=[]
    if mode=='pull':
        svg += grp('mod', rect(860,170,330,150,RD,rx=20,sw=6)+txt(1025,226,'JSON:API',42,RD)+txt(1025,300,'MODULE',30,WH))
        svg += grp('ring', circ(1025,245,168,RD,fill='none',sw=6))
        svg += arrow(1230,245,RD,'arr')
        tws=[tw('.mod',{'x':-330},{'x':210},D*.14,D*.55,'power3.inOut'),
             tw('.ring',{'x':-330,'scale':.7,'opacity':0,'transformOrigin':'50% 50%'},{'x':210,'scale':1.12,'opacity':1,'transformOrigin':'50% 50%'},D*.3,D*.55,'sine.inOut','yoyo:true,repeat:1'),
             tw('.arr',{'opacity':0,'x':-30},{'opacity':1,'x':60},D*.45,D*.45,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='puzzle':
        svg += puzzle(330,120,210,CY,'pz pz0')+puzzle(560,120,210,GN,'pz pz1')+puzzle(330,300,170,PU,'pz pz2')
        svg += puzzle(880,110,250,RD,'pz pzmain','JSON:API')
        svg += badge(1005,420,'EK ALAG HISSA',RD,'late',30)
        for i in range(3):
            tws.append(tw(f'.pz{i}',{'y':-160,'opacity':0,'rotation':-12},{'y':0,'opacity':1,'rotation':0},D*(.08+i*.14),D*.42,'back.out(1.6)'))
        tws += [tw('.pzmain',{'x':420,'y':-120,'rotation':16,'opacity':0},{'x':0,'y':0,'rotation':0,'opacity':1},D*.42,D*.45,'back.out(1.5)'),
                tto('.pzmain',{'scale':1.07,'transformOrigin':'50% 50%'},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='detach':
        svg = win(200,60,820,340,CY,'WEBSITE','sitewin')
        svg += grp('mod', rect(700,170,330,150,RD,rx=20,sw=6)+txt(865,226,'JSON:API',42,RD)+txt(865,300,'MODULE',30,WH))
        svg += door(1330,80,300,330,GN,'doorwrap','doorleaf','API DARWAZA')
        tws=[tw('.mod',{'x':0,'y':0,'rotation':0,'opacity':1},{'x':-60,'y':150,'rotation':-9,'opacity':.12},D*.3,D*.5,'power3.in'),
             tw('.doorleaf',{'scaleX':.25,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*.45,D*.45,'power3.inOut'),
             checkbadge_t(D,.82)]
        svg += checkbadge(1480,52,44,GN,'pop')
    else: # remove unused
        svg = win(300,50,1200,360,CY,'WEBSITE FRAME','sitewin')
        labs=[('JSON:API',GN),('OLD PLUGIN',RD),('TEST MODULE',RD),('BLOG',CY),('DEMO TOOL',RD),('SHOP',CY)]
        for i,(lab,c) in enumerate(labs):
            x=390+(i%3)*370; y=140+(i//3)*140
            svg += grp(f'mod{i}', rect(x,y,320,108,c,rx=16,sw=4)+txt(x+160,y+68,lab,34,c))
            tws.append(tw(f'.mod{i}',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*(.04+i*.06),D*.3,'back.out(1.7)'))
        for j,i in enumerate([1,2,4]):
            tws.append(tw(f'.mod{i}',{'y':0,'rotation':0,'opacity':1},{'y':170,'rotation':14,'opacity':0},D*(.48+j*.12),D*.2,'power3.in'))
        svg += badge(900,30,'BEKAAR MODULE HATAO',RD,'late',30)
    return svg,tws

def checkbadge_t(D,at):
    return tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*at,.4,'back.out(2.2)')

def c_question_orbit(D,mode='orbit'):
    tws=[]
    if mode=='orbit':
        svg = txt(900,288,'?',190,YL,cls='bigq',weight='Cond')
        items=[('APP',CY),('DATA',RD),('PHONE',GN),('SITE',PU)]
        import math; inner=circ(900,226,196,CY,fill='none',sw=3,op=.4)
        for i,(lab,c) in enumerate(items):
            a=math.radians(i*90+20); x=900+196*math.cos(a); y=226+196*math.sin(a)
            inner += grp(f'orb{i}', circ(x,y,64,c,sw=5)+txt(x,y+12,lab,28,WH))
        svg += grp('orbit',inner)
        svg += badge(280,58,'API MATLAB?',YL,'late',32)
        tws=[tw('.orbit',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':200,'transformOrigin':'50% 50%'},D*.05,D*.9,'sine.inOut'),
             tto('.bigq',{'scale':1.12,'transformOrigin':'50% 50%'},D*.2,D*.7,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='empty':
        svg=''
        for i in range(4):
            x=230+i*370
            svg += grp(f'ecard{i}', rect(x,90,320,260,'#64748B',rx=22,sw=4)+txt(x+160,240,'?',110,'#94A3B8',weight='Cond')
                       + txt(x+160,322,'NUMBER?',32,'#94A3B8'))
            tws.append(tw(f'.ecard{i}',{'y':190,'opacity':0,'rotation':(i%2)*8-4},{'y':0,'opacity':1,'rotation':0},D*(.08+i*.13),D*.42,'back.out(1.5)'))
        svg += grp('nonum', line(300,380,1500,60,RD,sw=12))
        tws += [tw('.nonum',{'scaleX':0,'transformOrigin':'0% 100%'},{'scaleX':1,'transformOrigin':'0% 100%'},D*.55,D*.35,'power3.out'),
                tto('.ecard1,.ecard3',{'y':-16},D*.78,D*.2,'sine.inOut','yoyo:true,repeat:1,stagger:.12')]
    else: # data cards? badges
        labs=['CUSTOMER','ORDER','EMAIL','REPORT']
        svg=''
        for i,lab in enumerate(labs):
            x=230+i*370
            svg += datacard(x,110,320,230,RD,lab,f'dcard dc{i}','▤')
            svg += checkbadge(x+320,110,46,YL,f'qb qb{i}','?')
            tws.append(tw(f'.dc{i}',{'y':170,'opacity':0},{'y':0,'opacity':1},D*(.06+i*.1),D*.4,'back.out(1.5)'))
            tws.append(tw(f'.qb{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*(.4+i*.13),.38,'back.out(2.2)'))
        tws.append(tto('.qb0,.qb1,.qb2,.qb3',{'scale':.9,'transformOrigin':'50% 50%'},D*.82,D*.16,'sine.inOut','yoyo:true,repeat:1,stagger:.08'))
    return svg,tws

def c_door_flow(D,mode='request'):
    tws=[]
    if mode=='request':
        svg = phone(170,80,240,340,CY,'APP','appphone')
        svg += door(760,60,300,350,CY,'doorwrap','doorleaf','API')
        svg += datacard(1330,110,340,230,GN,'DATA','datacard','▦')
        svg += line(430,230,740,230,CY,'path1',sw=6,dash='18 14')+line(1080,230,1310,230,GN,'path2',sw=6,dash='18 14')
        svg += packet(450,230,YL,'pkt p1')+packet(1100,230,GN,'pkt p2')
        tws=[tw('.doorleaf',{'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.3,'transformOrigin':'0% 50%'},D*.22,D*.4,'power3.inOut'),
             tw('.p1',{'x':0,'opacity':1},{'x':300,'opacity':1},D*.1,D*.38,'power2.inOut'),
             tw('.p2',{'x':0,'opacity':0},{'x':220,'opacity':1},D*.52,D*.4,'power2.inOut'),
             tw('.path1,.path2',{'strokeDashoffset':0},{'strokeDashoffset':-320},D*.08,D*.85,'none'),
             tto('.appphone',{'y':-16,'rotation':-2,'transformOrigin':'50% 50%'},D*.15,D*.75,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='ask':
        svg = phone(200,90,260,330,CY,'APP','appphone')
        svg += grp('bubble', rect(560,80,620,170,YL,rx=44,sw=5)
                   + path('M600 250 L560 330 L700 250',YL,sw=5,fill='rgba(2,6,23,.9)')
                   + txt(870,152,'YE JAANKARI',44,WH)+txt(870,212,'DE DO!',44,YL))
        svg += door(1330,90,300,330,CY,'doorwrap','doorleaf','API')
        svg += packet(900,350,YL,'pkt')
        tws=[tw('.bubble',{'scale':.4,'opacity':0,'transformOrigin':'0% 100%'},{'scale':1,'opacity':1,'transformOrigin':'0% 100%'},D*.12,D*.42,'back.out(1.8)'),
             tw('.pkt',{'x':-260,'y':0,'opacity':1},{'x':360,'y':-60,'opacity':1},D*.4,D*.5,'power2.inOut'),
             tw('.doorleaf',{'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.35,'transformOrigin':'0% 50%'},D*.62,D*.32,'power3.inOut'),
             tto('.bubble',{'y':-14},D*.6,D*.35,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='out':
        svg = door(240,60,300,350,RD,'doorwrap','doorleaf','API')
        labs=['CUSTOMER','ORDER','REPORT']
        for i,lab in enumerate(labs):
            svg += datacard(700+i*360,120+(i%2)*110,320,200,RD,lab,f'outcard oc{i}','▤')
            tws.append(tw(f'.oc{i}',{'x':-520,'y':30,'opacity':0,'rotation':-8},{'x':0,'y':-20,'opacity':1,'rotation':2},D*(.16+i*.17),D*.48,'power3.out'))
        tws += [tw('.doorleaf',{'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.22,'transformOrigin':'0% 50%'},D*.08,D*.38,'power3.inOut'),
                tto('.oc0,.oc1,.oc2',{'y':-44},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1,stagger:.1')]
    elif mode=='catalog':
        svg = door(180,70,280,330,CY,'doorwrap','doorleaf','API')
        svg += grp('listboard', rect(1080,50,560,360,GN,rx=22,sw=5)+txt(1360,116,'DATA LIST',40,GN))
        labs=['CUSTOMER','ORDER','EMAIL']
        for i,lab in enumerate(labs):
            svg += grp(f'lrow lr{i}', rect(1130,150+i*84,460,64,GN,rx=14,sw=3)+txt(1360,192+i*84,lab,32,WH))
            svg += packet(520,150+i*90,YL,f'pkt pk{i}')
            tws.append(tw(f'.pk{i}',{'x':0,'opacity':1},{'x':560,'opacity':1},D*(.12+i*.2),D*.36,'power2.inOut'))
            tws.append(tw(f'.lr{i}',{'x':120,'opacity':0},{'x':0,'opacity':1},D*(.42+i*.2),D*.32,'back.out(1.6)'))
        tws.append(tw('.doorleaf',{'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.3,'transformOrigin':'0% 50%'},D*.08,D*.4,'power3.inOut'))
    return svg,tws

def c_hotel(D):
    svg = grp('keyboard', rect(1050,40,560,250,OR,rx=20,sw=5)+txt(1330,96,'ROOM KEYS',34,OR))
    for r in range(2):
        for cc in range(4):
            n=r*4+cc+101
            svg += grp(f'rkey rk{r*4+cc}', rect(1090+cc*128,120+r*82,104,64,YL,rx=12,sw=3)+txt(1142+cc*128,162+r*82,str(n),30,WH))
    svg = grp('boardwrap',svg)
    svg += grp('desk', rect(300,300,760,44,OR,rx=14,fill='rgba(251,146,60,.35)',sw=4)
               + rect(360,344,60,80,OR,rx=8,sw=3)+rect(940,344,60,80,OR,rx=8,sw=3)
               + txt(680,282,'RECEPTION',40,OR))
    svg += person(680,180,95,CY,'clerk')
    svg += person(240,250,105,GN,'guest')
    svg += bell(920,262,44,YL,'bell')
    svg += grp('roomcard', rect(430,330,190,110,YL,rx=14,sw=4)+txt(525,374,'ROOM',28,YL)+txt(525,426,'204',38,WH))
    tws=[tw('.roomcard',{'x':430,'y':-160,'rotation':10,'opacity':0},{'x':-140,'y':0,'rotation':-4,'opacity':1},D*.3,D*.55,'power2.inOut'),
         tto('.bell',{'rotation':16,'transformOrigin':'50% 0%'},D*.18,D*.6,'sine.inOut','yoyo:true,repeat:3'),
         tw('.rk5',{'scale':1,'transformOrigin':'50% 50%'},{'scale':1.3,'transformOrigin':'50% 50%'},D*.35,D*.5,'sine.inOut','yoyo:true,repeat:1'),
         tto('.guest',{'x':60},D*.2,D*.7,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_split(D,mode='public'):
    tws=[]
    if mode=='public':
        svg = txt(480,70,'PUBLIC',44,GN)+txt(1320,70,'PRIVATE',44,RD)
        for i,lab in enumerate(['PAGE','BLOG']):
            svg += datacard(280+i*0,120+i*160,400,140,GN,lab,f'pub pc{i}','▤')
        for i,lab in enumerate(['CUSTOMER','ORDER']):
            svg += datacard(1120,120+i*160,400,140,RD,lab,f'priv pv{i}','▤')
        svg += line(900,60,900,420,YL,'divider',sw=9,dash='22 14')
        svg += lock(900,240,74,YL,'dividerlock')
        for i in range(2):
            tws.append(tw(f'.pc{i}',{'x':-260,'opacity':0},{'x':0,'opacity':1},D*(.08+i*.14),D*.42,'back.out(1.5)'))
            tws.append(tw(f'.pv{i}',{'x':260,'opacity':0},{'x':0,'opacity':1},D*(.2+i*.14),D*.42,'back.out(1.5)'))
        tws += [tw('.divider',{'strokeDashoffset':0},{'strokeDashoffset':-360},D*.1,D*.85,'none'),
                tw('.dividerlock',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.55,.45,'back.out(2)'),
                tto('.dividerlock',{'rotation':-6,'transformOrigin':'50% 50%'},D*.75,D*.22,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='owner':
        svg = person(330,220,115,GN,'owner')+txt(330,412,'MALIK',34,GN)
        svg += datacard(620,120,430,220,GN,'PRIVATE DATA','dcard','▦')
        svg += grp('wall', rect(1180,50,70,360,RD,rx=14,fill='rgba(127,29,29,.6)',sw=5))
        svg += person(1480,220,115,RD,'outsider',mask=True)+txt(1480,412,'BAHAR WALA',34,RD)
        svg += packet(500,220,GN,'pkt')
        svg += checkbadge(1330,90,48,RD,'pop','✕')
        tws=[tw('.pkt',{'x':-60,'opacity':1},{'x':110,'opacity':1},D*.12,D*.4,'power2.inOut'),
             tw('.wall',{'scaleY':0,'transformOrigin':'50% 100%'},{'scaleY':1,'transformOrigin':'50% 100%'},D*.3,D*.45,'back.out(1.4)'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.66,.42,'back.out(2.2)'),
             tto('.outsider',{'x':-46},D*.55,D*.4,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='fields':
        svg = grp('respcard', rect(430,50,940,360,CY,rx=24,sw=5)+txt(900,122,'API RESPONSE',40,CY))
        fields=[('NAAM',GN,'keep'),('ORDER',GN,'keep'),('GHAR KA PATA',RD,'fade'),('PHONE',RD,'fade'),('NOTE',RD,'fade')]
        for i,(lab,c,k) in enumerate(fields):
            y=150+i*52
            svg += grp(f'field {k} fd{i}', rect(520,y,760,42,c,rx=12,sw=3)+txt(560,y+31,lab,28,WH,anchor='start')
                       + (txt(1210,y+31,'✓',30,GN) if k=='keep' else txt(1210,y+31,'✕',30,RD)))
            tws.append(tw(f'.fd{i}',{'x':-140,'opacity':0},{'x':0,'opacity':1},D*(.06+i*.08),D*.36,'power3.out'))
        for j,i in enumerate([2,3,4]):
            tws.append(tw(f'.fd{i}',{'opacity':1,'x':0},{'opacity':.12,'x':180},D*(.5+j*.13),D*.28,'power2.in'))
        tws.append(tto('.fd0,.fd1',{'scale':1.03,'transformOrigin':'50% 50%'},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1,stagger:.1'))
    else: # shrink vault
        svg = vault(560,40,680,380,RD,'bigvault')
        labs=['CUSTOMER','ORDER','EMAIL','REPORT','NOTE','PHONE']
        for i,lab in enumerate(labs):
            x=640+(i%3)*190; y=110+(i//3)*130
            svg += grp(f'mini mn{i}', rect(x,y,170,96,YL,rx=12,sw=3)+txt(x+85,y+60,lab,24,WH))
            tws.append(tw(f'.mn{i}',{'scale':.5,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*(.06+i*.07),D*.36,'back.out(1.7)'))
        for j,i in enumerate([2,3,4,5]):
            tws.append(tw(f'.mn{i}',{'opacity':1,'scale':1,'transformOrigin':'50% 50%'},{'opacity':0,'scale':.3,'transformOrigin':'50% 50%'},D*(.48+j*.1),D*.26,'power2.in'))
        tws += [tw('.bigvault',{'scale':1,'transformOrigin':'50% 50%'},{'scale':.78,'transformOrigin':'50% 50%'},D*.55,D*.4,'power3.inOut'),
                badge_t(D,'KAM DATA = KAM KHATRA',GN)]
        svg += badge(900,438,'KAM DATA = KAM KHATRA',GN,'late',30)
    return svg,tws

def badge_t(D,s,c):
    return tw('.late',{'scale':1.7,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.7,.4,'power4.in')

def c_guard(D,mode='scan'):
    tws=[]
    if mode=='scan':
        svg = person(420,230,130,CY,'guard')+txt(420,424,'PEHREDAAR',34,CY)
        svg += grp('idcard', rect(760,110,520,250,YL,rx=22,sw=5)+person(900,220,72,YL,'idperson')
                   + txt(1130,200,'ID CARD',40,WH)+txt(1130,262,'HAQDAAR?',36,YL))
        svg += grp('beam', path('M560 170 L760 120 L760 350 L560 300 Z',CY,sw=3,fill='rgba(56,189,248,.20)',op=.9))
        svg += grp('scanline', line(790,120,790,350,CY,sw=8))
        svg += checkbadge(1420,150,58,YL,'pop','?')
        tws=[tw('.scanline',{'x':0},{'x':460},D*.18,D*.55,'sine.inOut','yoyo:true,repeat:1'),
             tw('.beam',{'opacity':.25},{'opacity':1},D*.12,D*.7,'sine.inOut','yoyo:true,repeat:1'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.62,.42,'back.out(2.2)'),
             tto('.guard',{'y':-14},D*.2,D*.7,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='check':
        svg = shield(520,226,165,GN,'hero')+checkbadge(520,226,66,GN,'pop')
        svg += checklist(860,80,700,[('HAQDAAR HAI?','ok'),('DATA PUBLIC?','ok'),('ACCESS DEIN?','ok')],rowh=112,c=GN)
        for i in range(3):
            tws.append(tw(f'.row{i}',{'x':220,'opacity':0},{'x':0,'opacity':1},D*(.14+i*.18),D*.4,'back.out(1.5)'))
        tws += [tw('.hero',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.08,D*.45,'back.out(1.7)'),
                tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.66,.42,'back.out(2.2)'),
                tto('.hero',{'y':-16},D*.55,D*.4,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='half':
        svg = shield(520,226,165,RD,'hero')
        svg += grp('halftick', path('M450 230 L505 292 L610 160',YL,'tickpath',sw=20))
        svg += checklist(860,80,700,[('JAANCH SHURU','ok'),('JAANCH ADHOORI','bad'),('ACCESS MIL GAYA','bad')],rowh=112,c=RD)
        for i in range(3):
            tws.append(tw(f'.row{i}',{'x':220,'opacity':0},{'x':0,'opacity':1},D*(.1+i*.16),D*.4,'back.out(1.5)'))
        tws += [tw('.tickpath',{'strokeDasharray':260,'strokeDashoffset':260},{'strokeDashoffset':130},D*.25,D*.45,'power2.out'),
                tw('.hero',{'rotation':0,'y':0,'transformOrigin':'50% 50%'},{'rotation':-9,'y':26,'transformOrigin':'50% 50%'},D*.6,D*.35,'power2.inOut'),
                tto('.hero',{'rotation':-5,'transformOrigin':'50% 50%'},D*.82,D*.16,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='return':
        svg = door(300,70,300,340,GN,'doorwrap','doorleaf','API')
        svg += grp('chair', rect(820,300,190,34,CY,rx=12,sw=4)+rect(838,190,34,120,CY,rx=10,sw=4)
                   + line(850,334,830,420,CY,sw=9)+line(980,334,1000,420,CY,sw=9))
        svg += person(915,190,105,GN,'guard')+txt(915,448,'PEHREDAAR WAPAS',30,GN)
        svg += grp('testbadge', rect(1180,110,440,150,YL,rx=22,sw=5)+txt(1400,174,'API TEST',46,YL)+txt(1400,242,'BINA LOGIN',34,WH))
        tws=[tw('.guard',{'x':520,'opacity':0},{'x':0,'opacity':1},D*.16,D*.5,'power3.out'),
             tw('.testbadge',{'scale':1.8,'opacity':0,'rotation':8,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'rotation':-3,'transformOrigin':'50% 50%'},D*.5,.42,'power4.in'),
             tw('.doorleaf',{'scaleX':.3,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*.62,D*.34,'power3.inOut'),
             tto('.guard',{'y':-12},D*.72,D*.24,'sine.inOut','yoyo:true,repeat:1')]
    else: # sweep safe zones
        svg = win(430,50,940,360,CY,'WEBSITE','sitewin')
        zones=''
        for i in range(4):
            x=520+i*210
            zones += grp(f'zone zn{i}', rect(x,150,180,190,GN,rx=16,sw=4)+txt(x+90,262,'SAFE',32,GN))
            tws.append(tw(f'.zn{i}',{'opacity':0,'scale':.7,'transformOrigin':'50% 50%'},{'opacity':1,'scale':1,'transformOrigin':'50% 50%'},D*(.34+i*.14),D*.3,'back.out(1.7)'))
        svg += grp('zones',zones)
        svg += grp('sweep', rect(470,110,26,280,YL,rx=13,fill=YL,sw=0))
        svg += magnifier(1500,180,96,'mag')
        tws += [tw('.sweep',{'x':0,'opacity':1},{'x':840,'opacity':1},D*.12,D*.72,'sine.inOut','yoyo:true,repeat:1'),
                tw('.mag',{'x':-120,'y':60},{'x':40,'y':150},D*.25,D*.65,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_empty_chair(D,mode='chair'):
    tws=[]
    if mode=='chair':
        svg = door(300,60,320,350,RD,'doorwrap','doorleaf','API DARWAZA')
        svg += grp('chair', rect(860,300,210,36,'#64748B',rx=12,sw=4)+rect(880,180,36,130,'#64748B',rx=10,sw=4)
                   + line(895,336,875,424,'#64748B',sw=9)+line(1035,336,1055,424,'#64748B',sw=9))
        svg += txt(965,118,'PEHREDAAR GAYAB',40,RD)
        for i,lab in enumerate(['CUSTOMER','ORDER']):
            svg += datacard(1240,128+i*158,360,140,RD,lab,f'outcard oc{i}','▤')
            tws.append(tw(f'.oc{i}',{'x':-430,'opacity':0},{'x':0,'opacity':1},D*(.26+i*.22),D*.42,'power3.out'))
        tws += [tw('.doorleaf',{'scaleX':1,'transformOrigin':'0% 50%'},{'scaleX':.18,'transformOrigin':'0% 50%'},D*.08,D*.4,'power3.inOut'),
                tto('.chair',{'rotation':-4,'transformOrigin':'50% 100%'},D*.4,D*.55,'sine.inOut','yoyo:true,repeat:1')]
    else: # clean front, data behind
        svg = win(380,60,900,340,GN,'SITE BILKUL THEEK','frontwin',GN)
        svg += grp('shine', path('M520 400 L820 60 L940 60 L640 400 Z',WH,sw=0,fill='rgba(248,250,252,.20)'))
        svg += checkbadge(1220,110,54,GN,'pop')
        for i,lab in enumerate(['DATA','REPORT']):
            svg += datacard(1330,168+i*146,330,126,RD,lab,f'behind bh{i}','▤')
            tws.append(tw(f'.bh{i}',{'x':-300,'y':-40,'opacity':0},{'x':0,'y':10,'opacity':1},D*(.34+i*.2),D*.42,'power3.out'))
        tws += [tw('.shine',{'x':-260,'opacity':0},{'x':420,'opacity':1},D*.15,D*.6,'power2.inOut'),
                tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.3,.4,'back.out(2.2)'),
                tto('.frontwin',{'y':-10},D*.3,D*.65,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_masked(D):
    svg = grp('gate', rect(1080,60,300,350,'#64748B',rx=16,sw=5)
               + ''.join(line(1130+i*56,80,1130+i*56,390,'#64748B',sw=10) for i in range(4))
               + txt(1230,448,'LOGIN GATE',30,'#94A3B8'))
    svg += lock(1230,235,66,'#94A3B8','gatelock')
    svg += person(420,240,130,RD,'attacker',mask=True)+txt(420,424,'ATTACKER',32,RD)
    svg += datacard(620,120,360,220,RD,'PRIVATE DATA','liftcard','▦')
    svg += arrow(1010,150,YL,'arr')
    tws=[tw('.liftcard',{'x':-160,'y':90,'rotation':-6},{'x':190,'y':-70,'rotation':6},D*.2,D*.58,'power2.inOut'),
         tto('.attacker',{'x':90},D*.2,D*.65,'sine.inOut','yoyo:true,repeat:1'),
         tw('.arr',{'opacity':0,'x':-40},{'opacity':1,'x':50},D*.45,D*.45,'sine.inOut','yoyo:true,repeat:1'),
         tto('.gatelock',{'rotation':-7,'transformOrigin':'50% 50%'},D*.5,D*.45,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_eye_read(D):
    svg = eye(620,226,640,CY,'hero')
    svg += datacard(1080,110,420,230,RD,'DATA','dcard','▦')
    svg += grp('broken', win(1120,334,300,104,'#64748B','SITE','bwin','#94A3B8')
               + line(1100,324,1440,452,RD,sw=12)+line(1440,324,1100,452,RD,sw=12))
    svg += badge(620,438,'PADHNA HAI, TODNA NAHI',CY,'late',30)
    tws=[tw('.iris',{'x':-90},{'x':110},D*.12,D*.6,'sine.inOut','yoyo:true,repeat:1'),
         tw('.dcard',{'x':240,'opacity':0},{'x':0,'opacity':1},D*.18,D*.45,'back.out(1.5)'),
         tw('.broken',{'scale':.5,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.52,D*.36,'back.out(1.7)'),
         tto('.hero',{'scale':1.05,'transformOrigin':'50% 50%'},D*.4,D*.55,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_domino(D,mode='topple'):
    tws=[]
    if mode=='topple':
        labs=[('DATA LEAK',RD),('BHAROSA',CY),('CUSTOMER',GN),('PAISA',YL)]
        svg=''
        for i,(lab,c) in enumerate(labs):
            x=260+i*370
            svg += datacard(x,110,320,300,c,lab,f'dom dm{i}','▤' if i else '▦')
            if i==0:
                tws.append(tw('.dm0',{'rotation':0,'transformOrigin':'50% 100%'},{'rotation':13,'transformOrigin':'50% 100%'},D*.22,D*.34,'power3.in'))
            else:
                tws.append(tw(f'.dm{i}',{'rotation':0,'transformOrigin':'50% 100%'},{'rotation':16,'transformOrigin':'50% 100%'},D*(.34+i*.15),D*.32,'power3.in'))
                tws.append(tto(f'.dm{i}',{'rotation':11,'transformOrigin':'50% 100%'},D*(.66+i*.08),D*.2,'sine.inOut','yoyo:true,repeat:1'))
        svg += badge(900,448,'CHHUPA DATA = BADA NUKSAN',RD,'late',30)
    else: # balloon burst fact
        svg = grp('balloon', circ(560,190,150,PU,sw=6,fill='rgba(167,139,250,.22)')+txt(560,174,'ANDAAZA',40,WH)+txt(560,248,'?',52,YL)
                  + path('M560 340 Q530 390 560 430',PU,sw=5))
        svg += grp('pin', line(880,120,760,220,YL,sw=9)+circ(895,108,26,YL,fill=YL,sw=0))
        svg += grp('fact', rect(1020,110,560,240,GN,rx=24,sw=6)+txt(1300,208,'PAKKI BAAT',52,GN)+txt(1300,282,'SIRF FACT',38,WH))
        svg += grp('burst',''.join(line(560,190,560+190*__import__('math').cos(a),190+190*__import__('math').sin(a),YL,sw=8) for a in [i*0.785 for i in range(8)]))
        tws=[tto('.balloon',{'scale':1.1,'transformOrigin':'50% 50%'},D*.08,D*.4,'sine.inOut','yoyo:true,repeat:1'),
             tw('.pin',{'x':90,'y':-50},{'x':-40,'y':20},D*.34,D*.3,'power3.in'),
             tw('.balloon',{'scale':1.1,'opacity':1,'transformOrigin':'50% 50%'},{'scale':.2,'opacity':0,'transformOrigin':'50% 50%'},D*.6,D*.22,'power3.in'),
             tw('.burst',{'scale':.3,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1.15,'opacity':1,'transformOrigin':'50% 50%'},D*.6,D*.3,'power2.out'),
             tw('.fact',{'x':300,'opacity':0},{'x':0,'opacity':1},D*.55,D*.42,'back.out(1.5)')]
    return svg,tws

def c_iceberg(D):
    svg = line(160,210,1640,210,CY,'water',sw=7,dash='26 16')
    svg += txt(300,180,'UPAR SE THEEK',34,CY)
    svg += grp('tip', path('M760 210 L900 60 L1040 210 Z',WH,sw=5,fill='rgba(248,250,252,.85)'))
    svg += grp('mass', path('M640 210 L1160 210 L1030 430 L780 430 Z',RD,sw=6,fill='rgba(239,68,68,.38)')
               + txt(900,320,'CHHUPA KHATRA',46,WH))
    svg += warntri(1330,330,60,'warn',RD)
    tws=[tw('.mass',{'y':-190,'opacity':.25},{'y':0,'opacity':1},D*.18,D*.6,'power3.out'),
         tw('.water',{'strokeDashoffset':0},{'strokeDashoffset':-420},D*.05,D*.9,'none'),
         tw('.warn',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*.58,.42,'back.out(2.2)'),
         tto('.tip',{'y':-14},D*.3,D*.65,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_version(D,mode='single',vers=('12.0.1',)):
    tws=[]
    if mode=='single':
        v=vers[0]
        svg = grp('vcard', rect(430,70,940,300,GN,rx=28,sw=6)+txt(900,152,'NAYA VERSION',38,GN)
                  + txt(900,318,v,118,WH,cls='vernum',weight='Cond'))
        svg += refresh(1480,150,86,GN,'spin')
        svg += checkbadge(1480,340,58,GN,'pop')
        tws=[tw('.vcard',{'y':-320,'scale':1.12,'opacity':0},{'y':0,'scale':1,'opacity':1},D*.1,D*.48,'bounce.out'),
             tw('.spin',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':540,'transformOrigin':'50% 50%'},D*.18,D*.72,'power2.inOut'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.68,.42,'back.out(2.2)')]
    elif mode=='double':
        svg=''
        for i,v in enumerate(vers):
            x=250+i*720
            svg += grp(f'vcard vc{i}', rect(x,90,620,270,GN,rx=26,sw=6)
                       + txt(x+310,162,'UPDATE',36,GN)+txt(x+310,310,v,102,WH,weight='Cond'))
            svg += checkbadge(x+620,90,52,GN,f'pop pp{i}')
            tws.append(tw(f'.vc{i}',{'x':(-520 if i==0 else 520),'opacity':0},{'x':0,'opacity':1},D*(.1+i*.2),D*.48,'back.out(1.4)'))
            tws.append(tw(f'.pp{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*(.55+i*.16),.4,'back.out(2.2)'))
        tws.append(tto('.vc0,.vc1',{'y':-14},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1,stagger:.12'))
    elif mode=='old':
        svg = grp('oldcard', rect(330,110,560,240,'#64748B',rx=24,sw=5)+txt(610,196,'DRUPAL 10',40,'#94A3B8')
                  + txt(610,296,'PURANA',56,WH,weight='Cond'))
        svg += arrow(930,230,GN,'arr')
        svg += grp('vcard', rect(1080,80,560,300,GN,rx=26,sw=6)+txt(1360,168,'KHAAS UPDATE',36,GN)
                   + txt(1360,292,'10.6.24',100,WH,weight='Cond'))
        svg += badge(1360,428,'SPECIAL BADGE',YL,'late',30)
        tws=[tw('.oldcard',{'x':-300,'opacity':0},{'x':0,'opacity':1},D*.08,D*.42,'back.out(1.5)'),
             tw('.vcard',{'x':380,'y':-80,'opacity':0,'rotation':6},{'x':0,'y':0,'opacity':1,'rotation':0},D*.34,D*.48,'back.out(1.5)'),
             tw('.arr',{'opacity':0,'x':-40},{'opacity':1,'x':50},D*.3,D*.55,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='stamp':
        svg = grp('vcard', rect(430,70,940,300,GN,rx=28,sw=6)+txt(900,152,'VERSION PHIR SE DEKHO',38,GN)
                  + txt(820,318,vers[0],112,WH,weight='Cond'))
        svg += grp('stamp', rect(1120,250,430,116,GN,rx=16,fill='rgba(2,6,23,.35)',sw=7)+txt(1335,328,'PAKKA ✓',56,GN))
        tws=[tw('.vcard',{'y':120,'opacity':0},{'y':0,'opacity':1},D*.08,D*.44,'back.out(1.5)'),
             tw('.stamp',{'scale':2.4,'opacity':0,'rotation':-18,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'rotation':-10,'transformOrigin':'50% 50%'},D*.52,.4,'power4.in'),
             tto('.vcard',{'y':8},D*.62,D*.3,'sine.inOut','yoyo:true,repeat:1')]
    else: # today two tasks
        svg = grp('task0', rect(250,90,620,260,CY,rx=24,sw=5)+txt(560,180,'VERSION',44,CY)+txt(560,272,'DEKHO',64,WH,weight='Cond'))
        svg += grp('task1', rect(950,90,620,260,RD,rx=24,sw=5)+txt(1260,180,'MODULE',44,RD)+txt(1260,272,'DEKHO',64,WH,weight='Cond'))
        svg += magnifier(900,330,84,'mag')
        tws=[tw('.task0',{'x':-380,'opacity':0},{'x':0,'opacity':1},D*.1,D*.45,'back.out(1.5)'),
             tw('.task1',{'x':380,'opacity':0},{'x':0,'opacity':1},D*.28,D*.45,'back.out(1.5)'),
             tw('.mag',{'x':-330,'y':-90},{'x':330,'y':-90},D*.45,D*.5,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_checklist_board(D,mode='three'):
    tws=[]
    if mode=='three':
        svg = grp('board', rect(430,36,940,386,YL,rx=26,sw=5)+txt(900,112,'AAJ HI — 3 KAAM',46,YL))
        svg += checklist(540,140,720,[('VERSION PATA KARO','q'),('MODULE DEKHO','q'),('UPDATE KARO','q')],rowh=92,c=YL)
        for i in range(3):
            tws.append(tw(f'.row{i}',{'x':-220,'opacity':0},{'x':0,'opacity':1},D*(.14+i*.2),D*.4,'back.out(1.5)'))
            tws.append(tto(f'.row{i} .tick',{'scale':1.5,'transformOrigin':'50% 50%'},D*(.5+i*.14),D*.2,'sine.inOut','yoyo:true,repeat:1'))
    elif mode=='health':
        svg = win(240,60,760,340,CY,'DASHBOARD','dash')
        svg += grp('pulse', path('M330 280 L500 280 L560 190 L640 350 L700 280 L920 280',GN,'pulseline',sw=9))
        svg += checklist(1120,70,560,[('UPDATE','ok'),('BACKUP','ok'),('LOG','ok')],rowh=104,c=GN)
        for i in range(3):
            tws.append(tw(f'.row{i}',{'x':220,'opacity':0},{'x':0,'opacity':1},D*(.2+i*.16),D*.4,'back.out(1.5)'))
        tws.append(tw('.pulseline',{'strokeDasharray':900,'strokeDashoffset':900},{'strokeDashoffset':0},D*.12,D*.7,'power2.inOut'))
    elif mode=='sequence':
        labs=[('PAGE',CY),('LOGIN',GN),('ORDER',YL)]
        svg=''
        for i,(lab,c) in enumerate(labs):
            x=250+i*500
            svg += win(x,80,420,260,c,lab,f'scr scr{i}')
            svg += checkbadge(x+420,80,50,GN,f'pop pp{i}')
            tws.append(tw(f'.scr{i}',{'y':180,'opacity':0},{'y':0,'opacity':1},D*(.08+i*.16),D*.42,'back.out(1.5)'))
            tws.append(tw(f'.pp{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*(.44+i*.16),.38,'back.out(2.2)'))
        svg += grp('scanbar', rect(230,370,26,60,YL,rx=13,fill=YL,sw=0))
        tws.append(tw('.scanbar',{'x':0},{'x':1300},D*.15,D*.75,'sine.inOut'))
    return svg,tws

def c_search(D,mode='version'):
    tws=[]
    if mode=='version':
        svg = win(380,50,1040,360,CY,'DASHBOARD','dash')
        svg += grp('verrow', rect(520,250,760,92,YL,rx=16,sw=5)+txt(900,312,'VERSION: 11.4.14',48,WH))
        for i in range(2):
            svg += rect(520,130+i*56,560-i*140,30,CY,rx=15,fill=CY,sw=0,op=.4)
        svg += magnifier(620,240,120,'mag')
        tws=[tw('.mag',{'x':0,'y':-60},{'x':560,'y':70},D*.15,D*.62,'sine.inOut','yoyo:true,repeat:1'),
             tw('.verrow',{'scale':1,'transformOrigin':'50% 50%'},{'scale':1.09,'transformOrigin':'50% 50%'},D*.55,D*.4,'sine.inOut','yoyo:true,repeat:1')]
    else: # module list scroll
        lines_=[('module: blog        ON',None),('module: shop        ON',None),
                ('module: jsonapi     ON ?',YL),('module: search      ON',None),('module: media       ON',None)]
        svg = terminal(430,40,940,380,lines_,'term',RD)
        svg += grp('hl', rect(470,222,860,56,RD,rx=14,fill='rgba(239,68,68,.22)',sw=4))
        svg += magnifier(1460,250,92,'mag')
        tws=[tw('.tscroll',{'y':70},{'y':-46},D*.12,D*.6,'power2.inOut'),
             tw('.hl',{'opacity':0,'scaleX':.4,'transformOrigin':'0% 50%'},{'opacity':1,'scaleX':1,'transformOrigin':'0% 50%'},D*.52,D*.34,'back.out(1.6)'),
             tw('.mag',{'x':-160,'y':-70},{'x':30,'y':90},D*.3,D*.62,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_update_progress(D,mode='progress'):
    tws=[]
    if mode=='progress':
        svg = grp('btn', rect(620,60,560,130,GN,rx=65,sw=6)+txt(900,146,'UPDATE KARO',52,WH))
        svg += grp('barwrap', rect(330,260,1140,74,GN,rx=37,fill='rgba(2,6,23,.9)',sw=5)
                   + grp('barfill', rect(342,272,1116,50,GN,rx=25,fill=GN,sw=0)))
        svg += txt(900,420,'0%',58,GN,cls='pct',weight='Cond')
        svg += checkbadge(1520,300,56,GN,'pop')
        tws=[tw('.btn',{'scale':.7,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.08,D*.4,'back.out(1.8)'),
             tw('.barfill',{'scaleX':0,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*.28,D*.58,'power2.inOut'),
             ('count','.pct',100,'%',D*.28,D*.58),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.84,.38,'back.out(2.2)'),
             tto('.btn',{'scale':1.06,'transformOrigin':'50% 50%'},D*.5,D*.45,'sine.inOut','yoyo:true,repeat:1')]
    else: # staging then live
        svg = win(200,90,560,300,YL,'TEST COPY','testwin',YL)
        svg += win(1060,90,560,300,GN,'ASLI SITE','livewin',GN)
        svg += refresh(480,240,72,YL,'spin')
        svg += arrow(800,240,GN,'arr')
        svg += checkbadge(760,90,50,GN,'pop pp0')+checkbadge(1620,90,50,GN,'pop pp1')
        tws=[tw('.spin',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':540,'transformOrigin':'50% 50%'},D*.12,D*.5,'power2.inOut'),
             tw('.pp0',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.5,.4,'back.out(2.2)'),
             tw('.arr',{'opacity':0,'x':-40},{'opacity':1,'x':60},D*.5,D*.35,'power2.out'),
             tw('.livewin',{'opacity':.45,'scale':.94,'transformOrigin':'50% 50%'},{'opacity':1,'scale':1,'transformOrigin':'50% 50%'},D*.62,D*.32,'back.out(1.5)'),
             tw('.pp1',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.86,.36,'back.out(2.2)')]
    return svg,tws

def c_backup(D,mode='in'):
    tws=[]
    if mode=='in':
        svg = win(180,90,540,300,CY,'WEBSITE','sitewin')
        svg += vault(1080,50,520,360,GN,'vault')
        svg += grp('copywin', win(0,0,420,240,GN,'BACKUP COPY','',GN), 'transform="translate(240,120)"')
        svg += arrow(760,230,GN,'arr')
        tws=[tw('.copywin',{'x':0,'y':0,'scale':1,'opacity':1},{'x':820,'y':10,'scale':.62,'opacity':.95},D*.22,D*.58,'power2.inOut'),
             tw('.wheel',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':300,'transformOrigin':'50% 50%'},D*.5,D*.45,'power2.inOut'),
             tw('.arr',{'opacity':0,'x':-30},{'opacity':1,'x':50},D*.25,D*.55,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='restore':
        svg = vault(200,50,500,360,GN,'vault')
        svg += win(1080,80,560,320,GN,'SITE WAPAS CHALU','sitewin',GN)
        svg += grp('copywin', win(0,0,420,240,GN,'BACKUP','',GN), 'transform="translate(300,130)"')
        svg += checkbadge(1640,80,54,GN,'pop')
        tws=[tw('.copywin',{'x':0,'y':0,'scale':.66,'opacity':1},{'x':760,'y':-20,'scale':1,'opacity':1},D*.2,D*.58,'power2.inOut'),
             tw('.wheel',{'rotation':0,'transformOrigin':'50% 50%'},{'rotation':-300,'transformOrigin':'50% 50%'},D*.08,D*.45,'power2.inOut'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.8,.4,'back.out(2.2)')]
    else: # two vaults apart
        svg = vault(240,70,440,320,CY,'vault v1')+txt(460,438,'SITE KE PAAS',30,CY)
        svg += vault(1120,70,440,320,GN,'vault v2')+txt(1340,438,'ALAG JAGAH',30,GN)
        svg += line(700,230,1100,230,YL,'linkline',sw=7,dash='20 16')
        svg += packet(720,230,YL,'pkt')
        svg += grp('pin1', circ(460,40,20,RD,fill=RD,sw=0)+path('M460 40 L438 92 L482 92 Z',RD,sw=3,fill=RD))
        svg += grp('pin2', circ(1340,40,20,GN,fill=GN,sw=0)+path('M1340 40 L1318 92 L1362 92 Z',GN,sw=3,fill=GN))
        tws=[tw('.pkt',{'x':0,'opacity':1},{'x':360,'opacity':1},D*.2,D*.55,'power2.inOut'),
             tw('.linkline',{'strokeDashoffset':0},{'strokeDashoffset':-360},D*.08,D*.85,'none'),
             tto('.pin1,.pin2',{'y':-18},D*.3,D*.6,'sine.inOut','yoyo:true,repeat:1,stagger:.2')]
    return svg,tws

def c_clock_cards(D,mode='grey'):
    tws=[]
    if mode=='grey':
        svg = clock(900,190,150,YL,'clock')
        labs=['FEATURE 1','FEATURE 2','FEATURE 3']
        for i,lab in enumerate(labs):
            x=250+i*470
            svg += datacard(x,330,400,104,CY,lab,f'feat ft{i}','▤')
            tws.append(tw(f'.ft{i}',{'y':120,'opacity':0},{'y':0,'opacity':1},D*(.1+i*.12),D*.4,'back.out(1.5)'))
            tws.append(tw(f'.ft{i}',{'opacity':1},{'opacity':.32},D*(.55+i*.1),D*.3,'power2.inOut'))
        tws += [tw('.hand',{'rotation':0,'transformOrigin':'50% 100%'},{'rotation':300,'transformOrigin':'50% 100%'},D*.08,D*.85,'none'),
                tw('.hand2',{'rotation':0,'transformOrigin':'0% 50%'},{'rotation':120,'transformOrigin':'0% 50%'},D*.08,D*.85,'none')]
    elif mode=='push':
        svg=''
        for i in range(4):
            x=180+i*400
            svg += calendar(x,150,330,240,PU,f'cal cal{i}')
            tws.append(tw(f'.cal{i}',{'y':150,'opacity':0},{'y':0,'opacity':1},D*(.06+i*.1),D*.4,'back.out(1.5)'))
        svg += grp('upcard', rect(300,50,420,120,RD,rx=20,sw=5)+txt(510,128,'UPDATE',48,RD))
        svg += grp('handpush', circ(280,110,44,YL,fill='rgba(253,224,71,.3)',sw=5))
        tws += [tw('.upcard',{'x':0},{'x':1050},D*.3,D*.58,'power2.inOut'),
                tw('.handpush',{'x':0},{'x':1050},D*.3,D*.58,'power2.inOut'),
                badge_t(D,'',RD)]
        svg += badge(900,448,'HAR BAAR TAL GAYA',RD,'late',30)
    else: # timer 15 + list
        svg = clock(480,210,165,YL,'clock')+txt(480,440,'15 MINUTE',40,YL)
        svg += checklist(900,70,680,[('VERSION DEKHO','ok'),('BACKUP DEKHO','ok'),('LOG DEKHO','ok')],rowh=112,c=GN)
        for i in range(3):
            tws.append(tw(f'.row{i}',{'x':220,'opacity':0},{'x':0,'opacity':1},D*(.3+i*.16),D*.38,'back.out(1.5)'))
        tws += [tw('.hand',{'rotation':0,'transformOrigin':'50% 100%'},{'rotation':360,'transformOrigin':'50% 100%'},D*.08,D*.82,'none'),
                tto('.clock',{'scale':1.05,'transformOrigin':'50% 50%'},D*.4,D*.55,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_calendar_health(D):
    svg=''
    tws=[]
    for i,m in enumerate(['JAN','FEB','MAR']):
        svg += calendar(240+i*470,70,400,300,[CY,PU,GN][i],f'cal cal{i}',m)
        tws.append(tw(f'.cal{i}',{'scaleX':.12,'y':-70,'opacity':0,'transformOrigin':'50% 50%'},{'scaleX':1,'y':0,'opacity':1,'transformOrigin':'50% 50%'},D*(.08+i*.18),D*.42,'back.out(1.5)'))
        svg += checkbadge(240+i*470+400,70,48,GN,f'pop pp{i}')
        tws.append(tw(f'.pp{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*(.45+i*.16),.38,'back.out(2.2)'))
    svg += grp('pulse', path('M300 420 L700 420 L780 370 L860 448 L940 420 L1500 420',GN,'pulseline',sw=8))
    tws.append(tw('.pulseline',{'strokeDasharray':1400,'strokeDashoffset':1400},{'strokeDashoffset':0},D*.2,D*.72,'power2.inOut'))
    return svg,tws

def c_chain(D):
    svg=''
    tws=[]
    for i in range(5):
        x=330+i*260; y=200+(i%2)*46
        svg += grp(f'link lk{i}', f'<ellipse cx="{x}" cy="{y}" rx="120" ry="74" fill="none" stroke="{CY if i<4 else GN}" stroke-width="17"/>')
    svg += badge(900,64,'RECOVERY',YL,'late',34)
    svg += grp('spark', path('M900 130 L850 230 L920 230 L860 340',YL,'sparkpath',sw=12))
    for i in range(5):
        off = -170 if i<2 else (170 if i>2 else 0)
        tws.append(tw(f'.lk{i}',{'x':off,'y':(60 if i%2 else -60),'rotation':(i-2)*9,'transformOrigin':'50% 50%'},
                      {'x':0,'y':0,'rotation':0,'transformOrigin':'50% 50%'},D*(.14+i*.09),D*.5,'back.out(1.4)'))
    tws += [tw('.sparkpath',{'strokeDasharray':340,'strokeDashoffset':340},{'strokeDashoffset':0},D*.55,D*.32,'power2.out'),
            tto('.lk0,.lk1,.lk2,.lk3,.lk4',{'y':-12},D*.82,D*.16,'sine.inOut','yoyo:true,repeat:1,stagger:.07')]
    return svg,tws

def c_log(D,mode='log'):
    tws=[]
    if mode=='log':
        lines_=[('10:02  GET /page          200',None),('10:03  GET /blog          200',None),
                ('10:04  GET /jsonapi/user  ???',RD),('10:04  GET /jsonapi/order ???',RD),('10:05  GET /page          200',None)]
        svg = terminal(380,40,1040,380,lines_,'term',CY)
        svg += grp('hl', rect(420,210,960,104,RD,rx=14,fill='rgba(239,68,68,.20)',sw=4))
        svg += warntri(1500,260,58,'warn',RD)
        tws=[tw('.tscroll',{'y':80},{'y':-30},D*.1,D*.58,'power2.inOut'),
             tw('.hl',{'opacity':0},{'opacity':1},D*.55,D*.3,'power2.out'),
             tw('.warn',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*.66,.4,'back.out(2.2)'),
             tto('.warn',{'scale':.94,'transformOrigin':'50% 50%'},D*.85,D*.14,'sine.inOut','yoyo:true,repeat:1')]
    else: # failed login stack
        svg = grp('stack','')
        for i in range(5):
            y=330-i*58
            svg += grp(f'entry en{i}', rect(380,y,760,50,RD,rx=12,sw=3)+txt(420,y+36,'FAILED LOGIN',28,WH,anchor='start')
                       + txt(1100,y+36,'✕',30,RD))
            tws.append(tw(f'.en{i}',{'x':-320,'opacity':0},{'x':0,'opacity':1},D*(.1+i*.13),D*.36,'back.out(1.6)'))
        svg += bell(1420,190,105,RD,'bell')
        svg += txt(760,448,'',54,RD,cls='cnt',weight='Cond')
        tws += [tto('.bell',{'rotation':18,'transformOrigin':'50% 0%'},D*.55,D*.42,'sine.inOut','yoyo:true,repeat:3'),
                ('count','.cnt',5,' BAAR FAIL!',D*.15,D*.65)]
    return svg,tws

def c_key_change(D,mode='rotate'):
    tws=[]
    if mode=='rotate':
        svg = grp('oldkey', keyicon(560,210,150,'#94A3B8','k1')+line(380,120,740,300,RD,sw=14)+txt(560,392,'PURANI CHABI',34,'#94A3B8'))
        svg += arrow(800,210,GN,'arr')
        svg += grp('newkey', keyicon(1240,210,150,GN,'k2')+txt(1240,392,'NAYI CHABI',34,GN))
        svg += lock(900,110,58,YL,'toplock')
        tws=[tw('.oldkey',{'rotation':0,'opacity':1,'transformOrigin':'50% 50%'},{'rotation':-24,'opacity':.35,'transformOrigin':'50% 50%'},D*.3,D*.45,'power2.inOut'),
             tw('.newkey',{'scale':.4,'rotation':120,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'rotation':0,'opacity':1,'transformOrigin':'50% 50%'},D*.42,D*.5,'back.out(1.6)'),
             tw('.arr',{'opacity':0,'x':-40},{'opacity':1,'x':50},D*.3,D*.55,'sine.inOut','yoyo:true,repeat:1'),
             tto('.newkey',{'y':-16},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='2fa':
        svg = win(240,80,620,300,CY,'ADMIN LOGIN','loginwin')
        svg += grp('pw', rect(320,190,460,64,CY,rx=14,fill='none',sw=3)+txt(550,234,'••••••••••',36,WH))
        svg += phone(1080,60,250,360,GN,'','phone2fa')
        svg += shield(1205,210,82,GN,'hero')+checkbadge(1205,210,40,GN,'pop')
        svg += txt(1205,392,'APPROVE?',32,GN)
        svg += packet(900,220,YL,'pkt')
        tws=[tw('.pkt',{'x':-60,'opacity':1},{'x':150,'opacity':1},D*.2,D*.45,'power2.inOut'),
             tw('.phone2fa',{'y':160,'opacity':0},{'y':0,'opacity':1},D*.16,D*.45,'back.out(1.5)'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.62,.42,'back.out(2.2)'),
             tto('.hero',{'scale':1.1,'transformOrigin':'50% 50%'},D*.7,D*.28,'sine.inOut','yoyo:true,repeat:1')]
    else: # admin count remove
        svg=''
        for i in range(5):
            x=230+i*300
            bad = i==3
            svg += grp(f'admin ad{i}', rect(x,100,260,250,RD if bad else CY,rx=20,sw=4)
                       + person(x+130,210,72,RD if bad else CY,'ap')
                       + txt(x+130,322,'ADMIN '+(str(i+1)),30,WH))
            tws.append(tw(f'.ad{i}',{'y':170,'opacity':0},{'y':0,'opacity':1},D*(.06+i*.1),D*.4,'back.out(1.5)'))
        svg += txt(900,440,'',52,YL,cls='cnt',weight='Cond')
        tws += [('count','.cnt',5,' ADMIN KHATE',D*.12,D*.5),
                tw('.ad3',{'y':0,'rotation':0,'opacity':1},{'y':240,'rotation':16,'opacity':0},D*.68,D*.28,'power3.in')]
    return svg,tws

def c_team(D,mode='megaphone'):
    tws=[]
    if mode=='megaphone':
        svg = grp('mega', path('M420 190 L760 90 L760 360 L420 260 Z',YL,sw=6,fill='rgba(253,224,71,.20)')
                  + rect(360,180,70,150,YL,rx=16,sw=5)+line(470,262,470,380,YL,sw=14))
        svg += grp('waves',''.join(path(f'M{800+i*70} 130 Q{850+i*70} 225 {800+i*70} 320',YL,f'wave wv{i}',sw=8) for i in range(3)))
        for i in range(4):
            x=1120+(i%2)*300; y=110+(i//2)*200
            svg += person(x,y,82,[CY,GN,PU,OR][i],f'mate mt{i}')
            svg += checkbadge(x+78,y-78,36,RD,f'ab ab{i}','!')
            tws.append(tw(f'.mt{i}',{'scale':.4,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*(.3+i*.12),D*.38,'back.out(1.8)'))
            tws.append(tw(f'.ab{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*(.55+i*.1),.36,'back.out(2.2)'))
        tws += [tto('.mega',{'rotation':-6,'transformOrigin':'20% 50%'},D*.15,D*.7,'sine.inOut','yoyo:true,repeat:1'),
                tw('.wv0,.wv1,.wv2',{'opacity':.2,'x':-20},{'opacity':1,'x':36},D*.25,D*.6,'sine.inOut','yoyo:true,repeat:1,stagger:.14')]
    elif mode=='one':
        svg=''
        for i in range(3):
            x=420+i*480
            svg += person(x,220,105,'#64748B' if i!=1 else GN,f'mate mt{i}')
            tws.append(tw(f'.mt{i}',{'y':140,'opacity':0},{'y':0,'opacity':1},D*(.08+i*.13),D*.42,'back.out(1.5)'))
        svg += grp('respbadge', rect(760,330,380,92,GN,rx=46,sw=5)+txt(950,390,'ZIMMEDARI',40,GN))
        svg += checkbadge(1380,110,54,GN,'pop')
        tws += [tw('.respbadge',{'y':-330,'opacity':0},{'y':0,'opacity':1},D*.45,D*.45,'bounce.out'),
                tw('.mt1',{'scale':1,'transformOrigin':'50% 50%'},{'scale':1.14,'transformOrigin':'50% 50%'},D*.6,D*.35,'sine.inOut','yoyo:true,repeat:1'),
                tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.78,.38,'back.out(2.2)')]
    elif mode=='comments':
        labs=['DRUPAL','WORDPRESS','SHOPIFY','CUSTOM','DRUPAL']
        svg=''
        for i,lab in enumerate(labs):
            x=250+(i%3)*520; y=90+(i//3)*200
            c=RD if lab=='DRUPAL' else CY
            svg += grp(f'bub bb{i}', rect(x,y,440,140,c,rx=44,sw=5)
                       + path(f'M{x+70} {y+140} L{x+50} {y+196} L{x+150} {y+140}',c,sw=5,fill='rgba(2,6,23,.9)')
                       + txt(x+220,y+88,lab,42,WH))
            tws.append(tw(f'.bb{i}',{'y':170,'opacity':0,'scale':.7,'transformOrigin':'50% 50%'},{'y':0,'opacity':1,'scale':1,'transformOrigin':'50% 50%'},D*(.08+i*.13),D*.42,'back.out(1.7)'))
        tws.append(tto('.bb0,.bb4',{'scale':1.07,'transformOrigin':'50% 50%'},D*.76,D*.22,'sine.inOut','yoyo:true,repeat:1,stagger:.14'))
    return svg,tws

def c_oneline(D):
    svg=''
    tws=[]
    labs=['VERSION','MODULE','UPDATE','BACKUP','LOG']
    for i,lab in enumerate(labs):
        x=210+i*300
        svg += datacard(x,70,260,150,[CY,RD,GN,PU,OR][i],lab,f'small sm{i}','▤')
        tws.append(tw(f'.sm{i}',{'y':-160,'opacity':0},{'y':0,'opacity':1},D*(.05+i*.08),D*.36,'back.out(1.6)'))
        tws.append(tw(f'.sm{i}',{'opacity':1,'y':0},{'opacity':0,'y':-120},D*(.48+i*.06),D*.26,'power2.in'))
    svg += grp('oneline', rect(330,270,1140,110,YL,rx=55,sw=6)
               + txt(900,342,'DARWAZA + PEHREDAAR + UPDATE',46,WH))
    tws.append(tw('.oneline',{'scaleX':.2,'opacity':0,'transformOrigin':'50% 50%'},{'scaleX':1,'opacity':1,'transformOrigin':'50% 50%'},D*.55,D*.42,'back.out(1.5)'))
    tws.append(tto('.oneline',{'scale':1.04,'transformOrigin':'50% 50%'},D*.85,D*.14,'sine.inOut','yoyo:true,repeat:1'))
    return svg,tws

def c_doors_wall(D):
    svg = rect(180,50,1440,370,'#334155',rx=18,fill='rgba(2,6,23,.6)',sw=4)
    tws=[]
    for i in range(4):
        x=300+i*340
        extra = i in (1,3)
        svg += door(x,110,240,290,RD if extra else CY,f'dw dw{i}',f'dleaf dl{i}','BEKAAR' if extra else 'ZAROORI')
        tws.append(tw(f'.dl{i}',{'scaleX':.3,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*(.3+i*.16) if extra else D*.1,D*.36,'power3.inOut'))
        if extra:
            svg += lock(x+120,255,52,YL,f'dlock lk{i}')
            tws.append(tw(f'.lk{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*(.58+i*.12),.4,'back.out(2)'))
    return svg,tws

def c_send(D,mode='dev'):
    tws=[]
    if mode=='dev':
        svg = grp('vidcard', rect(240,110,520,300,RD,rx=24,sw=5)
                  + circ(500,230,74,RD,fill='rgba(127,29,29,.6)',sw=5)
                  + path('M478 192 L548 230 L478 268 Z',WH,sw=3,fill=WH)
                  + txt(500,356,'YE VIDEO',36,WH))
        svg += grp('desk2', rect(1080,300,560,40,CY,rx=12,sw=4)+line(1140,340,1140,420,CY,sw=10)+line(1580,340,1580,420,CY,sw=10))
        svg += person(1360,190,105,CY,'dev')+txt(1360,448,'DEVELOPER',32,CY)
        svg += packet(820,180,YL,'pkt')
        svg += grp('ask', rect(1040,40,640,96,YL,rx=48,sw=4)+txt(1360,104,'UPDATE KAB?',42,YL))
        tws=[tw('.vidcard',{'x':-200,'opacity':0},{'x':0,'opacity':1},D*.08,D*.42,'back.out(1.5)'),
             tw('.pkt',{'x':0,'y':0,'opacity':1},{'x':420,'y':-40,'opacity':1},D*.35,D*.45,'power2.inOut'),
             tw('.ask',{'scale':.5,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.62,D*.36,'back.out(1.8)'),
             tto('.dev',{'y':-14},D*.7,D*.28,'sine.inOut','yoyo:true,repeat:1')]
    elif mode=='friend':
        svg = phone(260,60,260,360,CY,'TUM','phone1')
        svg += phone(1280,60,260,360,GN,'DOST','phone2')
        svg += grp('sharebtn', circ(900,200,86,YL,sw=6,fill='rgba(2,6,23,.92)')
                   + circ(862,200,17,YL,fill=YL,sw=0)+circ(938,158,17,YL,fill=YL,sw=0)+circ(938,242,17,YL,fill=YL,sw=0)
                   + line(876,190,924,166,YL,sw=8)+line(876,210,924,234,YL,sw=8))
        svg += grp('vidcard', rect(760,320,280,104,RD,rx=16,sw=4)+txt(900,386,'VIDEO',36,WH))
        svg += packet(560,200,YL,'pkt')
        tws=[tw('.sharebtn',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1.12,'opacity':1,'transformOrigin':'50% 50%'},D*.2,D*.45,'back.out(1.9)'),
             tw('.pkt',{'x':0,'opacity':1},{'x':700,'opacity':1},D*.45,D*.45,'power2.inOut'),
             tto('.phone2',{'rotation':-4,'transformOrigin':'50% 50%'},D*.75,D*.24,'sine.inOut','yoyo:true,repeat:1'),
             tto('.sharebtn',{'scale':.96,'transformOrigin':'50% 50%'},D*.7,D*.28,'sine.inOut','yoyo:true,repeat:1')]
    else: # notice then customers
        svg = grp('notice', rect(300,70,560,320,YL,rx=22,sw=5)+txt(580,158,'SACH BATAO',48,YL)
                  + txt(580,238,'DATA BAHAR GAYA',36,WH)+txt(580,300,'MAAFI + FIX',36,GN))
        for i in range(3):
            x=1120+(i%2)*300; y=130+(i//2)*210
            svg += person(x,y,80,[CY,GN,PU][i],f'cust cu{i}')
            svg += packet(900,150+i*80,YL,f'pkt pk{i}')
            tws.append(tw(f'.pk{i}',{'x':0,'opacity':1},{'x':x-920,'opacity':1},D*(.3+i*.16),D*.36,'power2.inOut'))
            tws.append(tto(f'.cu{i}',{'y':-14},D*(.6+i*.1),D*.3,'sine.inOut','yoyo:true,repeat:1'))
        tws.append(tw('.notice',{'x':-320,'opacity':0,'rotation':-6},{'x':0,'opacity':1,'rotation':0},D*.08,D*.46,'back.out(1.5)'))
    return svg,tws

def c_trust_repair(D):
    svg = shield(760,226,180,CY,'hero')
    svg += path('M760 70 L720 170 L790 240 L730 380',RD,'crackline',sw=9)
    svg += grp('light', path('M760 70 L720 170 L790 240 L730 380',GN,'lightpath',sw=13))
    svg += person(1250,220,105,GN,'teller')+txt(1250,412,'SACH BATAYA',32,GN)
    svg += grp('speech', rect(1080,40,480,96,GN,rx=48,sw=4)+txt(1320,104,'SACH BATA DIYA',38,WH))
    tws=[tw('.crackline',{'strokeDasharray':420,'strokeDashoffset':420},{'strokeDashoffset':0},D*.1,D*.4,'power2.out'),
         tw('.lightpath',{'strokeDasharray':420,'strokeDashoffset':420},{'strokeDashoffset':0},D*.52,D*.42,'power2.inOut'),
         tw('.speech',{'scale':.5,'opacity':0,'transformOrigin':'50% 100%'},{'scale':1,'opacity':1,'transformOrigin':'50% 100%'},D*.4,D*.4,'back.out(1.8)'),
         tto('.hero',{'scale':1.06,'transformOrigin':'50% 50%'},D*.75,D*.24,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_rocket(D):
    svg = win(950,90,620,300,CY,'STARTUP SITE','sitewin')
    svg += grp('rocket', path('M520 60 Q640 180 610 330 L430 330 Q400 180 520 60 Z',RD,sw=6,fill='rgba(2,6,23,.92)')
               + circ(520,190,52,CY,sw=6,fill='rgba(56,189,248,.25)')
               + path('M440 300 L350 400 L455 380 Z',OR,sw=5,fill='rgba(251,146,60,.4)')
               + path('M600 300 L690 400 L585 380 Z',OR,sw=5,fill='rgba(251,146,60,.4)')
               + grp('flame', path('M470 340 Q520 470 570 340 Z',YL,sw=4,fill='rgba(253,224,71,.75)')))
    svg += checkbadge(1570,90,58,YL,'pop','?')
    svg += badge(1260,438,'DRUPAL PAR HAI?',YL,'late',32)
    tws=[tw('.rocket',{'y':190,'opacity':0},{'y':-30,'opacity':1},D*.1,D*.6,'power2.out'),
         tto('.flame',{'scaleY':1.35,'transformOrigin':'50% 0%'},D*.3,D*.6,'sine.inOut','yoyo:true,repeat:2'),
         tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.15,'transformOrigin':'50% 50%'},D*.58,.42,'back.out(2.2)'),
         tto('.rocket',{'x':36,'rotation':3,'transformOrigin':'50% 50%'},D*.7,D*.28,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_shield_button(D):
    svg = shield(560,210,160,GN,'hero')+checkbadge(560,210,60,GN,'pop')
    svg += txt(560,420,'CHAIN KI NEEND',34,GN)
    svg += grp('btn', rect(980,130,560,150,RD,rx=75,sw=6)+txt(1260,224,'UPDATE AAJ HI',50,WH))
    svg += bell(1260,360,58,YL,'bell')
    tws=[tw('.hero',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.1,D*.45,'back.out(1.7)'),
         tw('.btn',{'x':420,'opacity':0},{'x':0,'opacity':1},D*.3,D*.45,'back.out(1.5)'),
         tto('.btn',{'scale':1.07,'transformOrigin':'50% 50%'},D*.6,D*.38,'sine.inOut','yoyo:true,repeat:1'),
         tto('.bell',{'rotation':18,'transformOrigin':'50% 0%'},D*.55,D*.42,'sine.inOut','yoyo:true,repeat:2'),
         tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.5,.42,'back.out(2.2)')]
    return svg,tws

def c_locks_path(D):
    svg = win(200,80,520,300,CY,'PAGE','pagewin')
    svg += lock(460,230,80,GN,'pagelock')
    svg += path('M760 230 Q1050 90 1300 230 T1620 230',CY,'datapath',sw=8,dash='22 16')
    svg += datacard(1330,300,340,130,RD,'DATA','dcard','▦')
    for i,(x,y) in enumerate([(850,168),(1080,150),(1330,222)]):
        svg += lock(x,y,52,YL,f'pathlock pl{i}')
    tws=[tw('.datapath',{'strokeDashoffset':0},{'strokeDashoffset':-440},D*.08,D*.85,'none'),
         tw('.pagelock',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.2,.45,'back.out(2)')]
    for i in range(3):
        tws.append(tw(f'.pl{i}',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1.12,'transformOrigin':'50% 50%'},D*(.45+i*.15),.4,'back.out(2.2)'))
    tws.append(tto('.pl0,.pl1,.pl2',{'scale':.94,'transformOrigin':'50% 50%'},D*.85,D*.14,'sine.inOut','yoyo:true,repeat:1,stagger:.08'))
    return svg,tws

def c_bell_hand(D):
    svg = grp('upcard', rect(560,60,680,190,GN,rx=26,sw=6)+txt(900,152,'UPDATE AAYA',52,GN)+txt(900,216,'HALKE MEIN MAT LO',36,WH))
    svg += bell(900,360,72,YL,'bell')
    svg += grp('hand', circ(1380,300,64,OR,fill='rgba(251,146,60,.30)',sw=6)+txt(1380,318,'✋',56,WH))
    svg += line(1240,210,1420,390,RD,'stopline',sw=12)
    tws=[tw('.upcard',{'y':-260,'opacity':0},{'y':0,'opacity':1},D*.1,D*.46,'bounce.out'),
         tto('.bell',{'rotation':20,'transformOrigin':'50% 0%'},D*.3,D*.62,'sine.inOut','yoyo:true,repeat:3'),
         tw('.hand',{'x':260,'opacity':0},{'x':-60,'opacity':1},D*.42,D*.4,'power3.out'),
         tw('.stopline',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.68,.38,'back.out(2)')]
    return svg,tws

def c_comment_type(D):
    svg = grp('bubble', rect(330,70,1140,260,CY,rx=54,sw=6)
               + path('M520 330 L470 430 L680 330',CY,sw=6,fill='rgba(2,6,23,.92)')
               + txt(900,196,'',52,WH,cls='typetext')
               + txt(900,272,'COMMENT KARO',36,CY))
    svg += grp('cursorbar', rect(0,0,9,62,YL,rx=4,fill=YL,sw=0), 'transform="translate(560,150)"')
    svg += person(1560,300,90,GN,'commenter')
    tws=[tw('.bubble',{'scale':.6,'opacity':0,'transformOrigin':'20% 100%'},{'scale':1,'opacity':1,'transformOrigin':'20% 100%'},D*.08,D*.44,'back.out(1.7)'),
         ('type','.typetext','Meri site Drupal par hai',D*.3,D*.55),
         tw('.cursorbar',{'x':0},{'x':660},D*.3,D*.55,'none'),
         tto('.cursorbar',{'opacity':0},D*.88,D*.1,'steps(1)','yoyo:true,repeat:1'),
         tto('.commenter',{'y':-16},D*.5,D*.45,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_subscribe(D):
    svg = txt(900,190,'AIVI DARKNET',118,WH,cls='logo',weight='Cond')
    svg += grp('subbtn', rect(590,250,620,120,RD,rx=60,sw=6,fill='rgba(127,29,29,.85)')
               + txt(900,330,'SUBSCRIBE',54,WH,cls='subtext'))
    svg += grp('cursor', path('M0 0 L0 74 L20 56 L34 92 L50 84 L36 50 L62 50 Z',YL,sw=4,fill=YL), 'transform="translate(1150,400)"')
    svg += bell(1420,310,62,YL,'bell')
    tws=[tw('.logo',{'scale':.6,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.06,D*.46,'back.out(1.8)'),
         tw('.subbtn',{'y':170,'opacity':0},{'y':0,'opacity':1},D*.3,D*.44,'back.out(1.6)'),
         tw('.cursor',{'x':160,'y':60},{'x':-160,'y':-70},D*.5,D*.36,'power2.inOut'),
         tto('.subbtn',{'scale':.94,'transformOrigin':'50% 50%'},D*.84,D*.14,'sine.inOut','yoyo:true,repeat:1'),
         tto('.bell',{'rotation':18,'transformOrigin':'50% 0%'},D*.8,D*.18,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

def c_guard_door(D,mode='alert'):
    tws=[]
    if mode=='alert':
        svg = door(620,60,340,350,GN,'doorwrap','doorleaf','API DARWAZA')
        svg += person(1180,220,125,GN,'guard')+shield(1180,300,62,GN,'gshield')
        svg += checkbadge(620,60,54,GN,'pop')
        svg += packet(420,230,YL,'pkt')
        tws=[tw('.pkt',{'x':0,'opacity':1},{'x':180,'opacity':1},D*.15,D*.4,'power2.inOut'),
             tw('.doorleaf',{'scaleX':.35,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*.5,D*.4,'power3.inOut'),
             tw('.pop',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.72,.42,'back.out(2.2)'),
             tto('.guard',{'y':-14},D*.3,D*.65,'sine.inOut','yoyo:true,repeat:1')]
    else: # goodbye close
        svg = door(560,60,340,350,GN,'doorwrap','doorleaf','API DARWAZA')
        svg += person(1170,220,125,CY,'guard')
        svg += grp('wavearm', line(1240,190,1360,90,CY,sw=16)+circ(1372,82,26,YL,fill=YL,sw=0))
        svg += lock(730,235,66,GN,'doorlock')
        svg += badge(900,448,'DARWAZA SAMBHAL KAR',GN,'late',32)
        tws=[tw('.doorleaf',{'scaleX':.25,'transformOrigin':'0% 50%'},{'scaleX':1,'transformOrigin':'0% 50%'},D*.14,D*.5,'power3.inOut'),
             tw('.doorlock',{'scale':0,'transformOrigin':'50% 50%'},{'scale':1,'transformOrigin':'50% 50%'},D*.58,.45,'back.out(2)'),
             tto('.wavearm',{'rotation':22,'transformOrigin':'0% 100%'},D*.3,D*.62,'sine.inOut','yoyo:true,repeat:2')]
    return svg,tws

def c_locked_out(D):
    svg = win(430,50,940,360,CY,'BINA LOGIN VIEW','browser')
    svg += lock(900,215,110,RD,'biglock')
    svg += txt(900,382,'PRIVATE DATA NAHI DIKHA',40,GN)
    svg += grp('ghostcard', datacard(1180,110,300,150,'#475569','PRIVATE','gc','▦'))
    svg += person(300,260,95,CY,'viewer')
    tws=[tw('.biglock',{'scale':.5,'opacity':0,'transformOrigin':'50% 50%'},{'scale':1,'opacity':1,'transformOrigin':'50% 50%'},D*.2,D*.48,'back.out(1.8)'),
         tw('.ghostcard',{'opacity':.85,'x':0},{'opacity':.12,'x':120},D*.45,D*.42,'power2.inOut'),
         tto('.biglock',{'rotation':-6,'transformOrigin':'50% 50%'},D*.68,D*.3,'sine.inOut','yoyo:true,repeat:1'),
         tto('.viewer',{'x':40},D*.25,D*.65,'sine.inOut','yoyo:true,repeat:1')]
    return svg,tws

MAP = [
 ('vault-door-cards-out', lambda D: c_vault_open(D)),
 ('login-untouched-folder-read', lambda D: c_login_untouched(D)),
 ('clapper-dashboard-alerts', lambda D: c_clapper(D)),
 ('blocks-assemble-windows', lambda D: c_blocks_windows(D,'many')),
 ('crack-spreads-window', lambda D: c_crack(D,'crack')),
 ('warning-banner-drop', lambda D: c_banner(D)),
 ('probe-beams-tap-sites', lambda D: c_probes(D,'probe')),
 ('cve-id-card-typing', lambda D: c_idcard(D,'cve')),
 ('module-pull-out-ring', lambda D: c_module(D,'pull')),
 ('question-orbit-icons', lambda D: c_question_orbit(D,'orbit')),
 ('api-door-request-packet', lambda D: c_door_flow(D,'request')),
 ('hotel-reception-keycard', lambda D: c_hotel(D)),
 ('app-speech-bubble-ask', lambda D: c_door_flow(D,'ask')),
 ('public-private-split-lock', lambda D: c_split(D,'public')),
 ('guard-scanner-id-check', lambda D: c_guard(D,'scan')),
 ('access-checklist-shield', lambda D: c_guard(D,'check')),
 ('half-tick-drooping-shield', lambda D: c_guard(D,'half')),
 ('open-door-empty-chair', lambda D: c_empty_chair(D,'chair')),
 ('masked-lift-private-card', lambda D: c_masked(D)),
 ('eye-reads-not-break', lambda D: c_eye_read(D)),
 ('leak-domino-topple', lambda D: c_domino(D,'topple')),
 ('empty-cards-no-numbers', lambda D: c_question_orbit(D,'empty')),
 ('guess-balloon-burst-fact', lambda D: c_domino(D,'balloon')),
 ('site-grid-few-yellow', lambda D: c_blocks_windows(D,'grid')),
 ('one-site-module-zoom', lambda D: c_blocks_windows(D,'zoom')),
 ('puzzle-module-attach', lambda D: c_module(D,'puzzle')),
 ('startup-rocket-question', lambda D: c_rocket(D)),
 ('data-cards-slide-out-door', lambda D: c_door_flow(D,'out')),
 ('clean-front-data-behind', lambda D: c_empty_chair(D,'clean')),
 ('iceberg-hidden-mass', lambda D: c_iceberg(D)),
 ('patch-seals-crack', lambda D: c_crack(D,'patch')),
 ('version-1201-slam-spin', lambda D: c_version(D,'single',('12.0.1',))),
 ('two-version-cards-ticks', lambda D: c_version(D,'double',('11.5.1','11.4.15'))),
 ('old-drupal-special-update', lambda D: c_version(D,'old')),
 ('three-tasks-checklist', lambda D: c_checklist_board(D,'three')),
 ('magnifier-version-row', lambda D: c_search(D,'version')),
 ('module-list-scroll-stop', lambda D: c_search(D,'module')),
 ('update-button-progress', lambda D: c_update_progress(D,'progress')),
 ('backup-copy-into-vault', lambda D: c_backup(D,'in')),
 ('module-detach-door-close', lambda D: c_module(D,'detach')),
 ('features-grey-clock', lambda D: c_clock_cards(D,'grey')),
 ('bandage-peel-real-patch', lambda D: c_crack(D,'bandage')),
 ('api-test-guard-returns', lambda D: c_guard(D,'return')),
 ('logged-out-lock-view', lambda D: c_locked_out(D)),
 ('owner-vs-outsider-wall', lambda D: c_split(D,'owner')),
 ('broken-chain-reconnect', lambda D: c_chain(D)),
 ('log-scroll-red-line', lambda D: c_log(D,'log')),
 ('data-cards-question-badges', lambda D: c_question_orbit(D,'cards')),
 ('old-key-to-new-key', lambda D: c_key_change(D,'rotate')),
 ('megaphone-team-alerts', lambda D: c_team(D,'megaphone')),
 ('calendar-months-health', lambda D: c_calendar_health(D)),
 ('cards-clear-one-line', lambda D: c_oneline(D)),
 ('staging-update-then-live', lambda D: c_update_progress(D,'staging')),
 ('page-login-order-sequence', lambda D: c_checklist_board(D,'sequence')),
 ('unused-modules-removed', lambda D: c_module(D,'remove')),
 ('extra-doors-locked', lambda D: c_doors_wall(D)),
 ('admin-cards-count-remove', lambda D: c_key_change(D,'admin')),
 ('admin-2fa-phone-shield', lambda D: c_key_change(D,'2fa')),
 ('api-data-catalogue-list', lambda D: c_door_flow(D,'catalog')),
 ('extra-fields-fade-out', lambda D: c_split(D,'fields')),
 ('vault-shrink-essential', lambda D: c_split(D,'shrink')),
 ('failed-login-stack-alarm', lambda D: c_log(D,'failed')),
 ('video-fly-developer-desk', lambda D: c_send(D,'dev')),
 ('written-question-checkboxes', lambda D: c_idcard(D,'question')),
 ('vault-restore-website', lambda D: c_backup(D,'restore')),
 ('two-vaults-apart', lambda D: c_backup(D,'two')),
 ('version-stamp-verify', lambda D: c_version(D,'stamp',('12.0.1 ✓',))),
 ('health-checklist-dashboard', lambda D: c_checklist_board(D,'health')),
 ('timer15-monthly-list', lambda D: c_clock_cards(D,'timer')),
 ('honest-notice-customers', lambda D: c_send(D,'notice')),
 ('trust-shield-light-repair', lambda D: c_trust_repair(D)),
 ('question-handoff-expert', lambda D: c_idcard(D,'expert')),
 ('scanner-sweep-safe-zones', lambda D: c_guard(D,'sweep')),
 ('one-member-responsibility', lambda D: c_team(D,'one')),
 ('update-pushed-calendars', lambda D: c_clock_cards(D,'push')),
 ('today-version-module-tasks', lambda D: c_version(D,'today')),
 ('calm-shield-urgent-button', lambda D: c_shield_button(D)),
 ('night-probe-calendar', lambda D: c_probes(D,'night')),
 ('comment-bubbles-systems', lambda D: c_team(D,'comments')),
 ('door-guard-alert-tick', lambda D: c_guard_door(D,'alert')),
 ('locks-page-and-datapath', lambda D: c_locks_path(D)),
 ('update-bell-dismiss-stop', lambda D: c_bell_hand(D)),
 ('share-video-friend-phone', lambda D: c_send(D,'friend')),
 ('comment-bubble-typing', lambda D: c_comment_type(D)),
 ('logo-subscribe-click', lambda D: c_subscribe(D)),
 ('door-close-guard-wave', lambda D: c_guard_door(D,'goodbye')),
]
assert len(MAP)==86, len(MAP)

def jsobj(d):
    parts=[]
    for k,v in d.items():
        parts.append(f"{k}:{json.dumps(v) if isinstance(v,str) else v}")
    return '{'+','.join(parts)+'}'

CSS = """
@font-face{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}
@font-face{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}
@font-face{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#020617;font-family:Sans,sans-serif}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;color:#F8FAFC;
background:radial-gradient(1200px 800px at 90% 0%,rgba(239,68,68,.34) 0%,rgba(2,6,23,0) 55%),
radial-gradient(1100px 900px at 0% 100%,rgba(37,99,235,.42) 0%,rgba(2,6,23,0) 55%),#020617}
#grid{position:absolute;inset:0;opacity:.16;background-image:linear-gradient(rgba(56,189,248,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(56,189,248,.35) 1px,transparent 1px);background-size:96px 96px}
#progress{position:absolute;top:0;left:0;height:12px;width:1920px;background:linear-gradient(90deg,#EF4444,#38BDF8);box-shadow:0 0 24px #EF4444;transform-origin:left;z-index:60}
#badge{position:absolute;top:40px;left:56px;z-index:60;font-family:SansB;font-size:38px;letter-spacing:2px;text-shadow:0 0 18px #38BDF8}
#badge i{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EF4444;box-shadow:0 0 18px #EF4444;margin-right:14px}
#topic{position:absolute;top:36px;right:56px;z-index:60;font-family:SansB;font-size:30px;color:#FCA5A5;background:rgba(127,29,29,.6);border:2px solid #EF4444;padding:12px 28px;border-radius:999px}
.scene{position:absolute;inset:0;opacity:0;z-index:5}
.title{position:absolute;top:102px;left:110px;width:1700px;font-family:Cond,sans-serif;color:#F8FAFC;letter-spacing:1px;text-align:center;line-height:1.02;text-shadow:0 0 30px rgba(56,189,248,.75),0 0 64px rgba(239,68,68,.4);z-index:20}
.visual{position:absolute;top:248px;left:60px;width:1800px;height:452px;z-index:10}
.vsvg{width:100%;height:100%}
.caption{position:absolute;top:720px;left:0;right:0;padding:0 120px;text-align:center;z-index:40}
.caption span{display:inline-block;background:#020617;border:3px solid rgba(56,189,248,.65);color:#F8FAFC;font-family:SansB;font-size:44px;line-height:1.32;padding:18px 42px;border-radius:28px;max-width:1500px;box-shadow:0 0 34px rgba(2,6,23,.8)}
.caption b{color:#FDE047}
#deco{position:absolute;left:0;right:0;bottom:0;height:110px;z-index:1;display:flex;align-items:flex-end;gap:14px;padding:0 60px}
.dbar{flex:1;border-radius:10px 10px 0 0;opacity:.30}
.particle{position:absolute;border-radius:50%;z-index:2}
"""

BACKDROP = ('<ellipse cx="900" cy="226" rx="780" ry="205" fill="none" stroke="#38BDF8" stroke-width="3" stroke-dasharray="18 16" opacity=".28"/>'
  '<rect x="36" y="120" width="22" height="240" rx="11" fill="#38BDF8" opacity=".30"/>'
  '<rect x="1742" y="90" width="22" height="270" rx="11" fill="#EF4444" opacity=".30"/>'
  '<line x1="120" y1="438" x2="1680" y2="438" stroke="#38BDF8" stroke-width="4" opacity=".30"/>'
  '<circle cx="120" cy="70" r="12" fill="#EF4444" opacity=".55"/><circle cx="1680" cy="386" r="12" fill="#38BDF8" opacity=".55"/>')

def build():
    starts, ends, total = TM['starts'], TM['ends'], TM['total']
    sections=[]; js=['window.__timelines=window.__timelines||{};','const tl=gsap.timeline({paused:true});']
    js.append(f'tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total:.2f},ease:"none"}},0);')
    js.append('tl.to(".particle",{y:-46,x:22,duration:5.5,yoyo:true,repeat:70,ease:"sine.inOut",stagger:.35},0);')
    kinds=[]
    for i,sc in enumerate(SC):
        n=i+1; st,en=starts[i],ends[i]; D=en-st
        kind,fn = MAP[i]; kinds.append(kind)
        svg,tws = fn(D)
        title=sc['title']; tsize = 118 if len(title)<=14 else 104 if len(title)<=20 else 92 if len(title)<=27 else 80
        sections.append(
          f'<section class="scene clip" id="sc{n}" data-start="{st:.2f}" data-duration="{D:.2f}" data-track-index="0">'
          f'<div class="title" id="ti{n}" style="font-size:{tsize}px">{H.escape(title)}</div>'
          f'<div class="visual" id="vi{n}"><svg class="vsvg" viewBox="0 0 1800 452" preserveAspectRatio="xMidYMid meet">{BACKDROP}{svg}</svg></div>'
          f'<div class="caption" id="cap{n}"><span>{sc["cap"]}</span></div></section>')
        js.append(f'tl.fromTo("#sc{n}",{{opacity:0}},{{opacity:1,duration:.24}}, {max(st-.12,0):.2f});')
        if i < len(SC)-1:
            js.append(f'tl.to("#sc{n}",{{opacity:0,duration:.24,ease:"power2.in"}},{en-.24:.2f});')
        js.append(f'tl.fromTo("#ti{n}",{{y:-50,scale:.88}},{{y:0,scale:1,duration:.45,ease:"back.out(1.9)"}},{st:.2f});')
        js.append(f'tl.fromTo("#cap{n}",{{y:38,opacity:0}},{{y:0,opacity:1,duration:.42,ease:"power3.out"}},{st+.08:.2f});')
        has_late_tween=False
        for k,t in enumerate(tws):
            if t[0]=='type':
                _,sel,text,at,dur=t
                js.append(f'const tp{n}_{k}={{v:0}};tl.to(tp{n}_{k},{{v:{len(text)},duration:{dur:.2f},ease:"none",'
                          f'onUpdate:()=>{{document.querySelector("#sc{n} {sel}").textContent={json.dumps(text)}.substring(0,Math.round(tp{n}_{k}.v));}}}},{st+at:.2f});')
            elif t[0]=='count':
                _,sel,target,suffix,at,dur=t
                js.append(f'const ct{n}_{k}={{v:0}};tl.to(ct{n}_{k},{{v:{target},duration:{dur:.2f},ease:"power2.out",'
                          f'onUpdate:()=>{{document.querySelector("#sc{n} {sel}").textContent=Math.round(ct{n}_{k}.v)+{json.dumps(suffix)};}}}},{st+at:.2f});')
            else:
                typ,sel,frm,to,at,dur,ease,extra=t
                if '.late' in sel: has_late_tween=True
                ex = (','+extra) if extra else ''
                if typ=='fromTo':
                    js.append(f'tl.fromTo("#sc{n} {sel}",{jsobj(frm)},{jsobj({**to,'duration':round(dur,2),'ease':ease})[:-1]}{ex}}},{st+at:.2f});')
                else:
                    js.append(f'tl.to("#sc{n} {sel}",{jsobj({**to,'duration':round(dur,2),'ease':ease})[:-1]}{ex}}},{st+at:.2f});')
        if 'class="late"' in svg and not has_late_tween:
            js.append(f'tl.fromTo("#sc{n} .late",{{scale:1.7,opacity:0,transformOrigin:"50% 50%"}},{{scale:1,opacity:1,transformOrigin:"50% 50%",duration:.4,ease:"power4.in"}},{st+D*.68:.2f});')
    js.append('window.__timelines["main"]=tl;tl.seek(0);')
    particles=''.join(f'<div class="particle" style="left:{(i*173)%1860+20}px;top:{(i*311)%1000+30}px;width:{5+(i%3)*4}px;height:{5+(i%3)*4}px;background:{"#ff5a6e" if i%2 else "#59e6ff"};box-shadow:0 0 14px {"#ff2a3c" if i%2 else "#00d5ff"};opacity:.5"></div>' for i in range(24))
    deco=''.join(f'<span class="dbar" style="height:{30+(i*37)%70}%;background:linear-gradient(180deg,{"#EF4444" if i%3==0 else "#38BDF8"},#1E3A8A)"></span>' for i in range(36))
    html_doc = ('<!doctype html>\n<html lang="hi" data-resolution="landscape"><head><meta charset="UTF-8"/>\n'
      '<meta name="viewport" content="width=1920, height=1080"/>\n'
      '<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>\n'
      f'<style>{CSS}</style></head><body>\n'
      f'<div id="root" data-style="dark-neon" data-composition-id="main" data-start="0" data-duration="{total:.2f}" data-width="1920" data-height="1080">\n'
      f'<div id="grid"></div>{particles}<div id="progress"></div>'
      '<div id="badge"><i></i>AIVI DARKNET</div><div id="topic">DRUPAL JSON:API</div>\n'
      + '\n'.join(sections)
      + f'\n<div id="deco">{deco}</div></div>\n<script>\n' + '\n'.join(js) + '\n</script></body></html>')
    assert 'HINDI MEIN' not in html_doc.upper().replace('HINDI MEIN','HINDI MEIN') or 'CYBER SECURITY • HINDI' not in html_doc
    assert 'CYBER SECURITY • HINDI MEIN' not in html_doc
    open('index.html','w').write(html_doc)
    json.dump(kinds, open('kinds.json','w'), indent=1)
    print('built scenes',len(sections),'kinds unique',len(set(kinds)),'html KB',len(html_doc)//1024)

if __name__=='__main__':
    build()
