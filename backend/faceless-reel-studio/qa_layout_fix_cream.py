# -*- coding: utf-8 -*-
"""AIVI CREAM layout (22 Dec 2026, Boss 3-style rule Style 1): rebuild scam/awareness scenes in Cream Premium Motion Graphics.
Badge+topic+big title at the top, ONE big full-frame visual in the middle (related to the sentence's key word),
subtitle separate and clean in the 65-72% band, no text behind the subtitle, no text-on-text,
no panel-template/icon-collage, never a footer. Same script/audio/timings (title/caption/timing parsed
from the old index.html). QA gate: no render without qa/aivi-qa.mjs PASS.
Usage: python3 qa_layout_fix_cream.py <scene-dir-name>   (overwrites index.html, old one becomes index-old-layout.html)"""
import json, os, re, sys, html, shutil
from collections import Counter

STUDIO = os.path.expanduser('~/workspace/faceless-reel-studio')
RED, BLUE, SKY, YEL, GRN, WHT, MUT, ORG = '#DC2626','#1D4ED8','#0369A1','#FDE047','#15803D','#FFFFFF','#78716C','#EA580C'

# ---------- SVG object builders: center (500,400) in 1000x800 box, accent c ----------
def O(body): return body
OBJECTS = {
 'photo': lambda c: f'<rect x="220" y="150" width="560" height="500" rx="36" fill="#292524" stroke="{c}" stroke-width="14"/><circle cx="360" cy="300" r="62" fill="{YEL}"/><path d="M250 620 L430 420 L560 540 L650 450 L750 620 Z" fill="{c}" opacity=".8"/><path d="M640 150 L780 150 L780 290" fill="none" stroke="{RED}" stroke-width="14"/>',
 'camera': lambda c: f'<rect x="190" y="260" width="620" height="380" rx="48" fill="#292524" stroke="{c}" stroke-width="14"/><rect x="380" y="190" width="240" height="80" rx="24" fill="{c}"/><circle cx="500" cy="450" r="130" fill="none" stroke="{c}" stroke-width="22"/><circle cx="500" cy="450" r="62" fill="{RED}"/><circle cx="720" cy="330" r="26" fill="{YEL}"/>',
 'server': lambda c: ''.join(f'<rect x="240" y="{170+i*165}" width="520" height="140" rx="26" fill="#292524" stroke="{c}" stroke-width="12"/><circle cx="320" cy="{240+i*165}" r="24" fill="{GRN if i<2 else RED}"/><rect x="390" y="{222+i*165}" width="300" height="36" rx="18" fill="{c}" opacity=".55"/>' for i in range(3)),
 'shield': lambda c: f'<path d="M500 110 L790 220 V430 C790 590 660 690 500 730 C340 690 210 590 210 430 V220 Z" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M370 430 L465 525 L650 320" fill="none" stroke="{GRN}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>',
 'lock': lambda c: f'<rect x="270" y="360" width="460" height="340" rx="44" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M360 360 V270 a140 140 0 0 1 280 0 V360" fill="none" stroke="{c}" stroke-width="44"/><circle cx="500" cy="500" r="52" fill="{YEL}"/><rect x="482" y="500" width="36" height="110" rx="18" fill="{YEL}"/>',
 'key': lambda c: f'<circle cx="350" cy="400" r="170" fill="none" stroke="{YEL}" stroke-width="52"/><path d="M490 400 H850 M730 400 V540 M850 400 V580" stroke="{YEL}" stroke-width="52" stroke-linecap="round" fill="none"/>',
 'warning': lambda c: f'<path d="M500 120 L860 700 H140 Z" fill="rgba(239,68,68,.16)" stroke="{RED}" stroke-width="20" stroke-linejoin="round"/><rect x="472" y="350" width="56" height="210" rx="28" fill="{YEL}"/><circle cx="500" cy="630" r="34" fill="{YEL}"/>',
 'gauge': lambda c: f'<path d="M160 620 A380 380 0 0 1 840 620" fill="none" stroke="{SKY}" stroke-width="76"/><path d="M660 330 A380 380 0 0 1 840 620" fill="none" stroke="{RED}" stroke-width="76"/><line x1="500" y1="620" x2="730" y2="380" stroke="{YEL}" stroke-width="30" stroke-linecap="round"/><circle cx="500" cy="620" r="52" fill="{WHT}"/>',
 'update': lambda c: f'<path d="M500 140 a270 270 0 1 1 -190 80" fill="none" stroke="{GRN}" stroke-width="52" stroke-linecap="round"/><path d="M270 110 L330 260 L180 240 Z" fill="{GRN}"/><path d="M500 300 V560 M400 460 L500 560 L600 460" fill="none" stroke="{YEL}" stroke-width="46" stroke-linecap="round" stroke-linejoin="round"/>',
 'check': lambda c: f'<circle cx="500" cy="400" r="290" fill="rgba(34,197,94,.14)" stroke="{GRN}" stroke-width="20"/><path d="M330 410 L460 540 L690 280" fill="none" stroke="{GRN}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/>',
 'cross': lambda c: f'<circle cx="500" cy="400" r="290" fill="rgba(239,68,68,.14)" stroke="{RED}" stroke-width="20"/><path d="M360 260 L640 540 M640 260 L360 540" stroke="{RED}" stroke-width="56" stroke-linecap="round"/>',
 'user': lambda c: f'<circle cx="500" cy="300" r="150" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M220 720 C220 560 350 500 500 500 C650 500 780 560 780 720 Z" fill="#292524" stroke="{c}" stroke-width="16"/><circle cx="500" cy="300" r="62" fill="{c}"/>',
 'door': lambda c: f'<rect x="300" y="110" width="400" height="600" rx="28" fill="#292524" stroke="{c}" stroke-width="16"/><rect x="350" y="170" width="300" height="220" rx="20" fill="{c}" opacity=".3"/><circle cx="640" cy="440" r="26" fill="{YEL}"/><path d="M180 710 H820" stroke="{c}" stroke-width="18" stroke-linecap="round"/>',
 'box': lambda c: f'<path d="M500 140 L820 300 V580 L500 720 L180 580 V300 Z" fill="#292524" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><path d="M180 300 L500 440 L820 300 M500 440 V720" fill="none" stroke="{c}" stroke-width="14"/><path d="M340 220 L660 360" stroke="{YEL}" stroke-width="30"/>',
 'tag': lambda c: f'<path d="M200 200 H560 L820 460 L560 720 L200 460 Z" fill="#292524" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><circle cx="330" cy="330" r="44" fill="none" stroke="{YEL}" stroke-width="24"/><path d="M420 520 L620 320" stroke="{YEL}" stroke-width="36" stroke-linecap="round"/>',
 'code': lambda c: f'<path d="M360 220 L180 400 L360 580 M640 220 L820 400 L640 580" fill="none" stroke="{c}" stroke-width="52" stroke-linecap="round" stroke-linejoin="round"/><line x1="560" y1="190" x2="440" y2="610" stroke="{YEL}" stroke-width="40" stroke-linecap="round"/>',
 'search': lambda c: f'<circle cx="440" cy="360" r="230" fill="rgba(56,189,248,.12)" stroke="{c}" stroke-width="34"/><line x1="620" y1="540" x2="830" y2="730" stroke="{c}" stroke-width="64" stroke-linecap="round"/><circle cx="440" cy="360" r="80" fill="none" stroke="{YEL}" stroke-width="22"/>',
 'phone': lambda c: f'<rect x="330" y="90" width="340" height="640" rx="52" fill="#292524" stroke="{c}" stroke-width="16"/><rect x="370" y="180" width="260" height="420" rx="24" fill="{c}" opacity=".25"/><path d="M400 520 L480 400 L540 470 L620 320" fill="none" stroke="{GRN}" stroke-width="24" stroke-linecap="round"/><circle cx="500" cy="665" r="24" fill="{RED}"/>',
 'globe': lambda c: f'<circle cx="500" cy="400" r="300" fill="rgba(56,189,248,.10)" stroke="{c}" stroke-width="16"/><ellipse cx="500" cy="400" rx="150" ry="300" fill="none" stroke="{c}" stroke-width="12"/><path d="M200 400 H800 M250 240 H750 M250 560 H750" stroke="{c}" stroke-width="12" fill="none"/>',
 'bug': lambda c: f'<ellipse cx="500" cy="440" rx="190" ry="240" fill="#292524" stroke="{RED}" stroke-width="16"/><circle cx="500" cy="210" r="90" fill="#292524" stroke="{RED}" stroke-width="14"/><path d="M500 260 V680 M330 360 L160 280 M330 500 L150 520 M670 360 L840 280 M670 500 L850 520 M440 140 L360 60 M560 140 L640 60" stroke="{RED}" stroke-width="26" stroke-linecap="round" fill="none"/><circle cx="465" cy="200" r="18" fill="{YEL}"/><circle cx="535" cy="200" r="18" fill="{YEL}"/>',
 'fire': lambda c: f'<path d="M500 90 C560 260 760 340 760 540 a260 240 0 1 1 -520 0 C240 380 360 300 410 190 C440 280 490 300 500 360 C540 270 480 190 500 90 Z" fill="rgba(249,115,22,.25)" stroke="{ORG}" stroke-width="16" stroke-linejoin="round"/><path d="M500 420 C550 500 620 540 620 620 a120 105 0 1 1 -240 0 C380 540 460 500 500 420Z" fill="{YEL}" opacity=".85"/>',
 'clock': lambda c: f'<circle cx="500" cy="400" r="300" fill="#292524" stroke="{c}" stroke-width="18"/>' + ''.join(f'<line x1="{500+250*__import__("math").sin(i*3.14159/6):.0f}" y1="{400-250*__import__("math").cos(i*3.14159/6):.0f}" x2="{500+285*__import__("math").sin(i*3.14159/6):.0f}" y2="{400-285*__import__("math").cos(i*3.14159/6):.0f}" stroke="{MUT}" stroke-width="14" stroke-linecap="round"/>' for i in range(12)) + f'<path d="M500 400 V220 M500 400 L650 480" stroke="{YEL}" stroke-width="36" stroke-linecap="round" fill="none"/><circle cx="500" cy="400" r="34" fill="{RED}"/>',
 'list': lambda c: f'<rect x="260" y="110" width="480" height="600" rx="36" fill="#292524" stroke="{c}" stroke-width="16"/>' + ''.join(f'<path d="M340 {250+i*150} l34 34 l60 -64" fill="none" stroke="{GRN}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><rect x="480" y="{228+i*150}" width="190" height="34" rx="17" fill="{MUT}" opacity=".7"/>' for i in range(3)),
 'bell': lambda c: f'<path d="M500 130 a230 230 0 0 1 230 230 c0 170 60 220 100 260 H170 c40 -40 100 -90 100 -260 a230 230 0 0 1 230 -230Z" fill="#292524" stroke="{YEL}" stroke-width="16" stroke-linejoin="round"/><circle cx="500" cy="700" r="52" fill="{YEL}"/><path d="M170 250 a340 340 0 0 1 90 -130 M830 250 a340 340 0 0 0 -90 -130" fill="none" stroke="{RED}" stroke-width="26" stroke-linecap="round"/>',
 'eye': lambda c: f'<path d="M110 400 C280 180 720 180 890 400 C720 620 280 620 110 400Z" fill="rgba(56,189,248,.12)" stroke="{c}" stroke-width="18" stroke-linejoin="round"/><circle cx="500" cy="400" r="140" fill="none" stroke="{c}" stroke-width="26"/><circle cx="500" cy="400" r="66" fill="{RED}"/>',
 'wifi': lambda c: f'<path d="M170 330 a470 470 0 0 1 660 0 M280 460 a320 320 0 0 1 440 0 M390 580 a170 170 0 0 1 220 0" fill="none" stroke="{c}" stroke-width="44" stroke-linecap="round"/><circle cx="500" cy="690" r="42" fill="{c}"/>',
 'download': lambda c: f'<path d="M500 120 V520 M330 360 L500 530 L670 360" fill="none" stroke="{c}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round"/><path d="M190 600 V700 H810 V600" fill="none" stroke="{YEL}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>',
 'gear': lambda c: ''.join(f'<rect x="462" y="90" width="76" height="150" rx="30" fill="{c}" transform="rotate({i*45} 500 400)"/>' for i in range(8)) + f'<circle cx="500" cy="400" r="215" fill="#292524" stroke="{c}" stroke-width="18"/><circle cx="500" cy="400" r="95" fill="none" stroke="{YEL}" stroke-width="30"/>',
 'doc': lambda c: f'<path d="M290 90 H620 L740 220 V710 H290 Z" fill="#292524" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><path d="M620 90 V220 H740" fill="none" stroke="{c}" stroke-width="14"/>' + ''.join(f'<rect x="360" y="{320+i*105}" width="{300 if i<3 else 190}" height="36" rx="18" fill="{MUT}" opacity=".75"/>' for i in range(4)),
 'chat': lambda c: f'<path d="M180 180 H820 V560 H460 L300 700 V560 H180 Z" fill="#292524" stroke="{c}" stroke-width="16" stroke-linejoin="round"/>' + ''.join(f'<circle cx="{360+i*140}" cy="370" r="42" fill="{YEL if i==1 else c}"/>' for i in range(3)),
 'pin': lambda c: f'<path d="M500 730 C500 730 220 460 220 300 a280 260 0 1 1 560 0 C780 460 500 730 500 730Z" fill="rgba(239,68,68,.16)" stroke="{RED}" stroke-width="18" stroke-linejoin="round"/><circle cx="500" cy="310" r="105" fill="none" stroke="{YEL}" stroke-width="30"/>',
 'wallet': lambda c: f'<rect x="170" y="230" width="660" height="380" rx="52" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M170 330 H830" stroke="{c}" stroke-width="12"/><rect x="580" y="420" width="250" height="120" rx="36" fill="{c}" opacity=".3" stroke="{c}" stroke-width="12"/><circle cx="660" cy="480" r="30" fill="{YEL}"/>',
 'coin': lambda c: f'<circle cx="500" cy="400" r="290" fill="rgba(250,204,21,.16)" stroke="#FACC15" stroke-width="22"/><circle cx="500" cy="400" r="225" fill="none" stroke="#FACC15" stroke-width="12" stroke-dasharray="26 18"/><path d="M500 250 V550 M400 330 a100 62 0 1 1 200 0 a100 62 0 1 1 -200 0" fill="none" stroke="{YEL}" stroke-width="34" stroke-linecap="round"/>',
 'graph': lambda c: f'<path d="M190 130 V680 H840" fill="none" stroke="{MUT}" stroke-width="18" stroke-linecap="round"/>' + ''.join(f'<rect x="{270+i*140}" y="{680-h}" width="92" height="{h}" rx="16" fill="{RED if i==3 else c}" opacity=".85"/>' for i,h in enumerate([180,300,240,430])) + f'<path d="M280 470 L450 350 L590 420 L800 210" fill="none" stroke="{GRN}" stroke-width="26" stroke-linecap="round"/><path d="M800 210 L720 215 M800 210 L795 295" stroke="{GRN}" stroke-width="26" stroke-linecap="round" fill="none"/>',
 'robot': lambda c: f'<rect x="240" y="240" width="520" height="420" rx="70" fill="#292524" stroke="{c}" stroke-width="16"/><line x1="500" y1="240" x2="500" y2="130" stroke="{c}" stroke-width="24"/><circle cx="500" cy="105" r="34" fill="{RED}"/><circle cx="390" cy="420" r="52" fill="{SKY}"/><circle cx="610" cy="420" r="52" fill="{SKY}"/><rect x="390" y="550" width="220" height="34" rx="17" fill="{MUT}"/><rect x="150" y="400" width="70" height="150" rx="30" fill="{c}"/><rect x="780" y="400" width="70" height="150" rx="30" fill="{c}"/>',
 'link': lambda c: f'<rect x="150" y="300" width="420" height="200" rx="100" fill="none" stroke="{c}" stroke-width="44" transform="rotate(-24 360 400)"/><rect x="430" y="300" width="420" height="200" rx="100" fill="none" stroke="{YEL}" stroke-width="44" transform="rotate(-24 640 400)"/>',
 'target': lambda c: ''.join(f'<circle cx="500" cy="400" r="{r}" fill="none" stroke="{col}" stroke-width="42"/>' for r,col in [(290,RED),(200,WHT),(115,RED)]) + f'<circle cx="500" cy="400" r="44" fill="{YEL}"/>',
 'hood': lambda c: f'<path d="M500 90 C720 90 820 280 820 470 C820 640 680 730 500 730 C320 730 180 640 180 470 C180 280 280 90 500 90Z" fill="#292524" stroke="{c}" stroke-width="16"/><ellipse cx="500" cy="430" rx="200" ry="240" fill="#020617" stroke="{MUT}" stroke-width="10"/><circle cx="425" cy="400" r="30" fill="{RED}"/><circle cx="575" cy="400" r="30" fill="{RED}"/><path d="M420 560 Q500 600 580 560" fill="none" stroke="{MUT}" stroke-width="20" stroke-linecap="round"/>',
 'bank': lambda c: f'<path d="M500 110 L860 300 H140 Z" fill="#292524" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><circle cx="500" cy="235" r="34" fill="{YEL}"/>' + ''.join(f'<rect x="{230+i*155}" y="360" width="72" height="260" rx="18" fill="{c}" opacity=".8"/>' for i in range(4)) + f'<rect x="160" y="650" width="680" height="56" rx="20" fill="{c}"/>',
 'browser': lambda c: f'<rect x="150" y="160" width="700" height="500" rx="40" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M150 280 H850" stroke="{c}" stroke-width="12"/><circle cx="230" cy="220" r="24" fill="{RED}"/><circle cx="310" cy="220" r="24" fill="#FACC15"/><circle cx="390" cy="220" r="24" fill="{GRN}"/><rect x="480" y="192" width="300" height="56" rx="28" fill="{MUT}" opacity=".5"/><path d="M300 560 L450 400 L560 490 L720 340" fill="none" stroke="{SKY}" stroke-width="30" stroke-linecap="round"/>',
 'cloud': lambda c: f'<path d="M300 620 a170 160 0 0 1 -20 -338 a230 220 0 0 1 430 -60 a180 170 0 0 1 60 398 Z" fill="rgba(56,189,248,.14)" stroke="{c}" stroke-width="18" stroke-linejoin="round"/><path d="M500 380 V600 M410 510 L500 600 L590 510" fill="none" stroke="{YEL}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"/>',
 'bolt': lambda c: f'<path d="M560 70 L250 470 H460 L400 730 L760 330 H540 Z" fill="rgba(253,224,71,.22)" stroke="{YEL}" stroke-width="18" stroke-linejoin="round"/>',
 'calendar': lambda c: f'<rect x="200" y="170" width="600" height="520" rx="40" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M200 320 H800" stroke="{c}" stroke-width="14"/><rect x="320" y="100" width="40" height="130" rx="20" fill="{RED}"/><rect x="640" y="100" width="40" height="130" rx="20" fill="{RED}"/>' + ''.join(f'<circle cx="{320+(i%3)*180}" cy="{430+(i//3)*150}" r="38" fill="{RED if i==4 else MUT}" opacity=".85"/>' for i in range(6)),
 'mail': lambda c: f'<rect x="150" y="230" width="700" height="420" rx="40" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M170 270 L500 520 L830 270" fill="none" stroke="{YEL}" stroke-width="30" stroke-linejoin="round"/>',
 'card': lambda c: f'<rect x="150" y="230" width="700" height="420" rx="48" fill="#292524" stroke="{c}" stroke-width="16"/><rect x="150" y="330" width="700" height="80" fill="{c}" opacity=".7"/><rect x="230" y="500" width="280" height="44" rx="22" fill="{MUT}"/><circle cx="720" cy="545" r="52" fill="{RED}" opacity=".8"/><circle cx="650" cy="545" r="52" fill="{YEL}" opacity=".8"/>',
 'finger': lambda c: ''.join(f'<path d="M{500-r} 640 V{430-r//3} a{r} {r} 0 0 1 {2*r} 0 V640" fill="none" stroke="{c}" stroke-width="30" stroke-linecap="round"/>' for r in [260,185,115]) + f'<line x1="500" y1="430" x2="500" y2="640" stroke="{YEL}" stroke-width="34" stroke-linecap="round"/>',
 'folder': lambda c: f'<path d="M170 240 a40 40 0 0 1 40 -40 H430 L520 300 H790 a40 40 0 0 1 40 40 V620 a40 40 0 0 1 -40 40 H210 a40 40 0 0 1 -40 -40 Z" fill="rgba(253,224,71,.14)" stroke="{YEL}" stroke-width="16" stroke-linejoin="round"/><path d="M170 380 H830" stroke="{YEL}" stroke-width="12"/>',
 'star': lambda c: f'<path d="M500 90 L600 330 L860 350 L660 520 L720 780 L500 630 L280 780 L340 520 L140 350 L400 330 Z" fill="rgba(250,204,21,.2)" stroke="#FACC15" stroke-width="16" stroke-linejoin="round"/>',
 'balance': lambda c: f'<line x1="500" y1="140" x2="500" y2="640" stroke="{c}" stroke-width="30"/><line x1="220" y1="220" x2="780" y2="220" stroke="{c}" stroke-width="26" stroke-linecap="round"/><path d="M220 220 L130 420 H310 Z M780 220 L690 420 H870 Z" fill="none" stroke="{YEL}" stroke-width="18" stroke-linejoin="round"/><path d="M110 420 a110 60 0 0 0 220 0 M670 420 a110 60 0 0 0 220 0" fill="none" stroke="{YEL}" stroke-width="20"/><rect x="350" y="640" width="300" height="50" rx="24" fill="{c}"/><circle cx="500" cy="140" r="38" fill="{RED}"/>',
 'puzzle': lambda c: f'<path d="M300 200 H440 a70 70 0 1 1 120 0 H700 V340 a70 70 0 1 0 0 120 V600 H560 a70 70 0 1 0 -120 0 H300 V460 a70 70 0 1 1 0 -120 Z" fill="rgba(56,189,248,.14)" stroke="{c}" stroke-width="16" stroke-linejoin="round"/>',
 'mic': lambda c: f'<rect x="420" y="110" width="160" height="340" rx="80" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M320 360 a180 180 0 0 0 360 0 M500 540 V680 M350 680 H650" fill="none" stroke="{c}" stroke-width="30" stroke-linecap="round"/><circle cx="500" cy="230" r="34" fill="{RED}"/>',
 'play': lambda c: f'<rect x="170" y="190" width="660" height="440" rx="44" fill="#292524" stroke="{c}" stroke-width="16"/><path d="M430 300 L650 410 L430 520 Z" fill="{RED}"/>',
 'question': lambda c: f'<circle cx="500" cy="400" r="300" fill="rgba(253,224,71,.10)" stroke="{YEL}" stroke-width="18"/><path d="M400 300 a105 105 0 1 1 150 95 c-34 14 -50 34 -50 80" fill="none" stroke="{YEL}" stroke-width="52" stroke-linecap="round"/><circle cx="500" cy="600" r="36" fill="{YEL}"/>',
 'trap': lambda c: f'<path d="M200 660 L500 220 L800 660 Z" fill="none" stroke="{RED}" stroke-width="18" stroke-linejoin="round"/>' + ''.join(f'<line x1="{300+i*100}" y1="660" x2="500" y2="300" stroke="{RED}" stroke-width="12" opacity=".6"/>' for i in range(5)) + f'<circle cx="500" cy="560" r="56" fill="{YEL}"/>',
 'tunnel': lambda c: ''.join(f'<rect x="{500-r}" y="{400-r*0.78:.0f}" width="{2*r}" height="{r*1.56:.0f}" rx="60" fill="none" stroke="{c}" stroke-width="16" opacity="{0.35+i*0.2}"/>' for i,r in enumerate([330,240,155])) + f'<circle cx="500" cy="400" r="52" fill="{YEL}"/>',
 'admin': lambda c: f'<path d="M230 560 L180 240 L380 400 L500 180 L620 400 L820 240 L770 560 Z" fill="rgba(250,204,21,.18)" stroke="#FACC15" stroke-width="16" stroke-linejoin="round"/><rect x="230" y="590" width="540" height="70" rx="24" fill="#FACC15" opacity=".8"/>',
 'sword': lambda c: f'<path d="M640 90 L760 210 L420 550 L300 430 Z" fill="rgba(56,189,248,.2)" stroke="{c}" stroke-width="14" stroke-linejoin="round"/><path d="M300 430 L180 550 M240 620 L380 480" stroke="{YEL}" stroke-width="44" stroke-linecap="round"/><circle cx="205" cy="655" r="40" fill="{RED}"/>',
 'stop': lambda c: f'<path d="M360 110 H640 L850 320 V560 L640 720 H360 L150 560 V320 Z" fill="rgba(239,68,68,.16)" stroke="{RED}" stroke-width="20" stroke-linejoin="round"/><rect x="330" y="360" width="340" height="90" rx="24" fill="{RED}"/>',
 'store': lambda c: f'<path d="M220 320 L270 170 H730 L780 320 a95 80 0 0 1 -190 0 a95 80 0 0 1 -180 0 a95 80 0 0 1 -190 0Z" fill="rgba(56,189,248,.16)" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><rect x="270" y="430" width="460" height="260" fill="#292524" stroke="{c}" stroke-width="14"/><rect x="430" y="520" width="140" height="170" fill="{YEL}" opacity=".7"/>',
 'ghost': lambda c: f'<path d="M260 700 V380 a240 260 0 0 1 480 0 V700 L620 600 L500 700 L380 600 Z" fill="rgba(148,163,184,.16)" stroke="{MUT}" stroke-width="16" stroke-linejoin="round"/><circle cx="415" cy="400" r="34" fill="{RED}"/><circle cx="585" cy="400" r="34" fill="{RED}"/><ellipse cx="500" cy="510" rx="42" ry="58" fill="{MUT}"/>',
 'otp': lambda c: ''.join(f'<rect x="{190+i*165}" y="300" width="135" height="200" rx="28" fill="#292524" stroke="{c}" stroke-width="13"/><circle cx="{257+i*165}" cy="400" r="30" fill="{YEL if i<3 else MUT}"/>' for i in range(4)),
 'chains': lambda c: f'<circle cx="350" cy="400" r="150" fill="none" stroke="{MUT}" stroke-width="40" stroke-dasharray="52 30"/><circle cx="650" cy="400" r="150" fill="none" stroke="{RED}" stroke-width="40" stroke-dasharray="52 30"/><path d="M470 300 L530 500" stroke="{YEL}" stroke-width="34" stroke-linecap="round"/>',
}
LABELS = {'photo':'PHOTO FILE','camera':'CAMERA','server':'SERVER','shield':'SURAKSHA','lock':'TAALA','key':'CHAABI','warning':'KHATRA','gauge':'KHATRA LEVEL','update':'UPDATE','check':'SAHI KAAM','cross':'GALAT','user':'ACCOUNT','door':'SIGNUP DARWAZA','box':'BACKUP BOX','tag':'VERSION','code':'CODE','search':'JAANCH','phone':'PHONE','globe':'INTERNET','bug':'KHAMI / BUG','fire':'AAG / KHATRA','clock':'SAMAY','list':'CHECK LIST','bell':'ALERT','eye':'NAZAR','wifi':'NETWORK','download':'DOWNLOAD','gear':'SETTING','doc':'FILE / REPORT','chat':'MESSAGE','pin':'LOCATION','wallet':'WALLET','coin':'PAISA','graph':'GRAPH','robot':'AI AGENT','link':'LINK','target':'NISHANA','hood':'HACKER','bank':'BANK','browser':'WEBSITE','cloud':'CLOUD','bolt':'TEZ ACTION','calendar':'TAAREEKH','mail':'EMAIL','card':'CARD','finger':'FINGERPRINT','folder':'FOLDER','star':'RATING','balance':'KANOON','puzzle':'PUZZLE','mic':'AAWAZ','play':'VIDEO','question':'SAWAAL','trap':'JAAL','tunnel':'SURANG / VPN','admin':'ADMIN','sword':'HAMLA','stop':'RUKO','store':'STORE / APP','ghost':'CHHUPA KHATRA','otp':'OTP CODE','chains':'ZANJEER'}
KEYWORDS = [
 ('photo', r'photo|tasveer|image|exif'), ('camera', r'camera|cctv'), ('server', r'server|gitlab|cisco|firewall|device'),
 ('otp', r'\botp\b'), ('wallet', r'wallet|crypto|bitcoin'), ('coin', r'paisa|paise|munafa|investment|return|rupay|₹'),
 ('robot', r'\bai\b|agent|skill|mcp|bot'), ('phone', r'phone|mobile|app\b'), ('key', r'chaabi|key|password|credential'),
 ('lock', r'taala|lock|band karo|band rakho'), ('shield', r'suraksha|safe|bachaav|bachao|protect'),
 ('warning', r'khatra|warning|dhyaan|alert'), ('bug', r'khami|bug|flaw|vulnerab|cve|exploit'),
 ('update', r'update|patch|fix|version'), ('backup' , r'backup'), ('user', r'account|khaata|user|signup|admin'),
 ('search', r'check|jaanch|dekho|milao|verify|scan'), ('code', r'code|script|command'),
 ('globe', r'internet|online|website|web\b|network'), ('eye', r'dekh|nazar|watch|spy'),
 ('clock', r'samay|din\b|ghante|turant|jaldi|der\b'), ('list', r'list|step|tareeka|kaam karo'),
 ('bell', r'khbar|khabar|news|soochna'), ('fire', r'aag|crash|jal\b'), ('graph', r'graph|badha|growth|score|level'),
 ('gauge', r'critical|gambhir|severity'), ('doc', r'file|report|document|data'), ('chat', r'message|chat|comment|dm\b'),
 ('pin', r'location|gps|jagah'), ('link', r'link|url'), ('target', r'nishana|target|hamla|attack'),
 ('hood', r'hacker|chor|chori|scam|jaal|fake|nakli'), ('bank', r'bank|payment'), ('browser', r'browser|site|page'),
 ('cloud', r'cloud'), ('mail', r'email|mail'), ('card', r'card'), ('download', r'download|install|lagao'),
 ('gear', r'setting|config'), ('calendar', r'taareekh|date|mahina|saal'), ('question', r'\?|socho|kya\b|kyun'),
 ('check', r'sahi|theek|ho gaya|complete|done'), ('cross', r'galat|mat karo|nahi\b|band\b'),
 ('star', r'star|rating|review|bharosa'), ('balance', r'kanoon|legal|police|report karo'),
 ('finger', r'fingerprint|biometric'), ('folder', r'folder'), ('play', r'video|reel|short'),
 ('wifi', r'wifi|vpn|relay'), ('tunnel', r'vpn|tunnel|relay|private'), ('trap', r'jaal|trap|phans'),
 ('admin', r'admin|permission|access'), ('store', r'store|market|shop'), ('ghost', r'chhupa|hidden|gayab'),
 ('chains', r'zanjeer|root|kabza|control'), ('bolt', r'tez|turant action'), ('mic', r'aawaz|voice|call'),
 ('puzzle', r'puzzle|samjho|matlab'), ('sword', r'hamla|attack|vaar'), ('stop', r'ruko|ruk\b|stop'),
 ('door', r'darwaza|entry|login'), ('tag', r'version|number'), ('box', r'box|dabba'),
]
KEYWORDS = [(k, re.compile(p)) for k, p in KEYWORDS if k in OBJECTS]
GENERIC = ['shield','eye','target','bell','clock','search','globe','gear','list','question','bolt','puzzle','star','doc','chat','browser','cloud','folder','play','balance']

def pick_object(text, i, used):
    cands = [k for k, rx in KEYWORDS if rx.search(text)]
    # first the candidate used least so far (a genuinely different visual, to prevent template repeats)
    cands.sort(key=lambda k: used.get(k, 0))
    for k in cands:
        if used.get(k, 0) < 2:
            return k
    for k in GENERIC:
        if used.get(k, 0) < 2:
            return k
    return min(OBJECTS, key=lambda k: used.get(k, 0))

def badge_svg(kind, x, y):
    if kind == 'warn':
        return f'<g transform="translate({x} {y})"><circle r="86" fill="#FEF2F2" stroke="{RED}" stroke-width="10"/><path d="M0 -52 L52 40 H-52 Z" fill="none" stroke="{YEL}" stroke-width="11" stroke-linejoin="round"/><rect x="-7" y="-18" width="14" height="34" rx="7" fill="{YEL}"/><circle cy="30" r="8" fill="{YEL}"/></g>'
    if kind == 'ok':
        return f'<g transform="translate({x} {y})"><circle r="86" fill="#F0FDF4" stroke="{GRN}" stroke-width="10"/><path d="M-42 2 L-12 34 L48 -34" fill="none" stroke="{GRN}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>'
    if kind == 'arrow':
        return f'<g transform="translate({x} {y})"><circle r="86" fill="#292524" stroke="{SKY}" stroke-width="10"/><path d="M-46 0 H40 M8 -36 L44 0 L8 36" fill="none" stroke="{YEL}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>'
    return f'<g transform="translate({x} {y})"><circle r="86" fill="#292524" stroke="{SKY}" stroke-width="10"/><circle cy="-34" r="13" fill="{SKY}"/><rect x="-11" y="-8" width="22" height="58" rx="11" fill="{SKY}"/></g>'

def ring_svg(style, c):
    if style == 0:
        return f'<circle cx="500" cy="400" r="372" fill="none" stroke="{c}" stroke-width="5" stroke-dasharray="22 18" opacity=".55"/></circle>'
    if style == 1:
        return ''.join(f'<path d="M{x} {y} h{dx} M{x} {y} v{dy}" stroke="{c}" stroke-width="14" stroke-linecap="round" opacity=".8"/>' for x,y,dx,dy in [(70,60,110,110),(930,60,-110,110),(70,740,110,-110),(930,740,-110,-110)])
    return ''.join(f'<line x1="500" y1="400" x2="{500+390*__import__("math").cos(a):.0f}" y2="{400+390*__import__("math").sin(a):.0f}" stroke="{c}" stroke-width="5" opacity=".30"/>' for a in [i*3.14159/8 for i in range(16)]) + f'<circle cx="500" cy="400" r="388" fill="none" stroke="{c}" stroke-width="4" opacity=".4"/>'

def env_svg(i, c):
    # Landscape full-frame environment: side neon columns, floor grid, particles (deterministic per scene)
    cols = ''.join(f'<rect x="{x}" y="{70+((i*37+j*53)%120)}" width="26" height="{300-((i*29+j*41)%140)}" rx="13" fill="{ORG if j%2 else '#F59E0B'}" opacity=".30"/>'
                   for j, x in enumerate([70,150,230,1545,1625,1705]))
    grid = ''.join(f'<line x1="{120+k*195}" y1="452" x2="{700+k*66}" y2="352" stroke="#D6A05A" stroke-width="3" opacity=".35"/>' for k in range(9))
    grid += ''.join(f'<line x1="60" y1="{y}" x2="1740" y2="{y}" stroke="#D6A05A" stroke-width="3" opacity="{o}"/>' for y,o in [(368,.16),(398,.22),(430,.3)])
    dots = ''.join(f'<circle cx="{90+((i*211+j*173)%1620)}" cy="{40+((i*97+j*61)%300)}" r="{4+(j%3)*2}" fill="{ORG if j%4==0 else '#F59E0B'}" opacity=".65"/>' for j in range(14))
    return (f'<ellipse cx="900" cy="226" rx="430" ry="205" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="20 16" opacity=".45">'
            f'</ellipse>'
            f'{cols}{grid}{dots}'
            f'<path d="M36 96 V36 H150 M1650 36 H1764 V96 M1764 356 V416 H1650 M150 416 H36 V356" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" opacity=".85"/>')

def parse_scenes(d):
    src = open(os.path.join(d, 'index.html'), encoding='utf-8').read()
    topic = re.search(r'id="topic">([^<]+)<', src).group(1).strip()
    total = float(re.search(r'data-duration="([\d.]+)" data-width', src).group(1))
    W = int(re.search(r'data-width="(\d+)"', src).group(1)); H = int(re.search(r'data-height="(\d+)"', src).group(1))
    scenes = []
    for m in re.finditer(r'<section class="scene[^"]*"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"[^>]*>(.*?)</section>', src, re.S):
        start, dur, body = float(m.group(1)), float(m.group(2)), m.group(3)
        tm = re.search(r'class="title"[^>]*>(.*?)</div>', body, re.S)
        if tm:
            title_html = tm.group(1).strip()
        else:  # batch7: .big b1/b2
            bigs = re.findall(r'class="big"[^>]*>(.*?)</div>', body, re.S)
            title_html = '<br>'.join(bigs[:2])
        cm = re.search(r'class="caption"><span[^>]*>(.*?)</span>', body, re.S)
        cap = cm.group(1).strip() if cm else ''
        scenes.append(dict(start=start, dur=dur, title=title_html, cap=cap))
    return topic, total, W, H, scenes

def plain(h): return html.unescape(re.sub(r'<[^>]+>', ' ', h)).strip()

def build(name):
    d = os.path.join(STUDIO, 'scenes', name)
    topic, total, W, H, scenes = parse_scenes(d)
    portrait = H > W
    used, kinds, secs, tl = Counter(), [], [], []
    for i, s in enumerate(scenes, 1):
        text = (plain(s['title']) + ' ' + plain(s['cap'])).lower()
        obj = pick_object(text, i, used); used[obj] += 1
        danger = bool(re.search(r'hack|khatra|chor|chori|fake|nakli|jaal|critical|exploit|scam|chhupa|galat|mat karo|band karo', text))
        safe = bool(re.search(r'update|backup|check|safe|theek|fix|bachaav|verify|sahi', text)) and not danger
        accent = RED if danger else (GRN if safe else ORG)
        badge = 'warn' if danger else ('ok' if safe else ('arrow' if i % 2 else 'info'))
        if obj in ('warning',) and badge == 'warn': badge = 'arrow'
        if obj in ('check',) and badge == 'ok': badge = 'arrow'
        ring = (i - 1) % 3
        kind = f'{obj}+{badge}+r{ring}'
        # kind repeat max 2: rotate ring/badge
        tries = 0
        while kinds.count(kind) >= 2 and tries < 12:
            ring = (ring + 1) % 3
            if tries >= 3: badge = ['warn','ok','arrow','info'][(tries) % 4]
            kind = f'{obj}+{badge}+r{ring}'; tries += 1
        kinds.append(kind)
        nums = re.findall(r'\d[\d,\.]*', plain(s['title']) + ' ' + plain(s['cap']))
        label = LABELS[obj] + ((' ' + nums[0]) if nums and obj in ('tag','update','gauge','server','coin','graph') else '')
        title_lines = [plain(x) for x in re.split(r'<br\s*/?>', s['title'])]
        longest = max(len(x) for x in title_lines) or 1
        if portrait:
            tsize = int(min(116, 990 / (0.50 * longest)))
            caplen = len(plain(s['cap']))
            csize = 46 if caplen <= 42 else (42 if caplen <= 58 else 38)
        else:
            tsize = int(min(104 if len(title_lines) < 2 else 70, 1720 / (0.50 * longest)))
            caplen = len(plain(s['cap']))
            csize = 44 if caplen <= 60 else (40 if caplen <= 80 else 36)
        flip = (i % 4 == 0 and obj not in ('code','tag','graph','sword'))
        if portrait:
            flip_t = ' transform="translate(1000 0) scale(-1 1)"' if flip else ''
            svg = (f'<svg class="vsvg" viewBox="0 0 1000 800" preserveAspectRatio="xMidYMid meet">'
                   f'<g class="ring">{ring_svg(ring, accent)}</g><g class="obj"{flip_t}>{OBJECTS[obj](accent)}</g><g class="bdg">{badge_svg(badge, 838, 150)}</g></svg>')
        else:
            # Landscape: ONE big object in the middle (452px tall) + a neon environment filling the whole frame
            sx = -0.54 if flip else 0.54
            svg = (f'<svg class="vsvg" viewBox="0 0 1800 452" preserveAspectRatio="xMidYMid meet">'
                   f'{env_svg(i, accent)}'
                   f'<g transform="translate(900 226) scale({sx} 0.54) translate(-500 -400)"><g class="ring">{ring_svg(ring, accent)}</g><g class="obj">{OBJECTS[obj](accent)}</g></g>'
                   f'<g class="bdg" transform="translate(1262 84) scale(0.82)">{badge_svg(badge, 0, 0)}</g></svg>')
        secs.append(f'''<section class="scene clip" id="sc{i}" data-start="{s['start']:.2f}" data-duration="{s['dur']:.2f}" data-track-index="0">
<div class="title" id="ti{i}" style="font-size:{tsize}px">{s['title']}</div>
<div class="visual" id="vi{i}">{svg}</div>
<div class="vlabel" id="lb{i}" style="border-color:{accent};color:{accent}">{html.escape(label)}</div>
<div class="caption"><span style="font-size:{csize}px">{s['cap']}</span></div>
</section>''')
        st, dur = s['start'], s['dur']
        tl.append(f'tl.fromTo("#sc{i}",{{opacity:0}},{{opacity:1,duration:.3}},{max(0,st-0.15):.2f});'
                  f'tl.fromTo("#ti{i}",{{y:-52,scale:.86}},{{y:0,scale:1,duration:.45,ease:"back.out(1.9)"}},{st:.2f});'
                  f'tl.fromTo("#vi{i}",{{y:44,scale:.97}},{{y:0,scale:1,duration:.55,ease:"power3.out"}},{st:.2f});'
                  f'tl.fromTo("#lb{i}",{{y:34}},{{y:0,duration:.4,ease:"power2.out"}},{st:.2f});'
                  f'tl.fromTo("#sc{i} .obj",{{y:18,scale:.96}},{{y:-18,scale:1.04,duration:1.15,yoyo:true,repeat:{max(2,int(dur/1.15)+1)},ease:"sine.inOut"}},{st:.2f});'
                  f'tl.fromTo("#sc{i} .bdg",{{scale:.9,rotation:-7}},{{scale:1.1,rotation:7,duration:.9,yoyo:true,repeat:{max(2,int(dur/0.9)+1)},ease:"sine.inOut"}},{st:.2f});'
                  f'tl.fromTo("#sc{i} .ring",{{rotation:-6}},{{rotation:6,duration:1.6,yoyo:true,repeat:{max(2,int(dur/1.6)+1)},ease:"sine.inOut"}},{st:.2f});'
                  + (f'tl.to("#sc{i}",{{opacity:0,duration:.28,ease:"power2.in"}},{st+dur-0.28:.2f});' if i < len(scenes) else ''))
    if portrait:
        css_layout = """.title{top:150px;left:40px;width:1000px}
.visual{top:418px;left:24px;width:1032px;height:706px}
.vlabel{top:1148px}
.caption{top:1280px;padding:0 40px}
#deco{position:absolute;left:0;right:0;bottom:0;height:330px;z-index:1;display:flex;align-items:flex-end;gap:14px;padding:0 36px}
"""
    else:
        css_layout = """.title{top:108px;left:110px;width:1700px}
.visual{top:258px;left:60px;width:1800px;height:446px}
.vlabel{top:656px}
.caption{top:720px;padding:0 120px}
#deco{position:absolute;left:0;right:0;bottom:0;height:150px;z-index:1;display:flex;align-items:flex-end;gap:14px;padding:0 60px}
"""
    bars = ''.join(f'<span class="dbar" style="height:{h}%;background:linear-gradient(180deg,{RED if j%3==0 else '#F59E0B'},{ORG})"></span>'
                   for j, h in enumerate([38,62,45,80,55,92,48,70,85,52,66,95,58,74,88,44,60,78,50,84,42,68,90,56]))
    doc = f'''<!doctype html>
<html lang="hi" data-resolution="{'portrait' if portrait else 'landscape'}"><head><meta charset="UTF-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:Cond;src:url(fonts/NotoSansDisplay-CondensedBold.ttf)}}
@font-face{{font-family:Sans;src:url(fonts/NotoSans-Regular.ttf)}}
@font-face{{font-family:SansB;src:url(fonts/NotoSans-Bold.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#FFF6E9;font-family:Sans,sans-serif}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;color:#201713;
background:radial-gradient(1200px 800px at 90% 0%,rgba(249,115,22,.30) 0%,rgba(255,246,233,0) 55%),
radial-gradient(1100px 900px at 0% 100%,rgba(245,158,11,.34) 0%,rgba(255,246,233,0) 55%),#FFF6E9}}
#progress{{position:absolute;top:0;left:0;height:12px;width:{W}px;background:linear-gradient(90deg,#EA580C,#F59E0B);box-shadow:0 0 18px rgba(234,88,12,.55);transform-origin:left;z-index:60}}
#badge{{position:absolute;top:40px;left:56px;z-index:60;font-family:SansB;font-size:38px;letter-spacing:2px;color:#201713}}
#badge i{{display:inline-block;width:22px;height:22px;border-radius:50%;background:#EA580C;box-shadow:0 0 14px rgba(234,88,12,.7);margin-right:14px}}
#topic{{position:absolute;top:36px;right:56px;z-index:60;font-family:SansB;font-size:30px;color:#9A3412;background:#FFFFFF;border:3px solid #EA580C;padding:12px 28px;border-radius:999px;box-shadow:0 8px 24px rgba(154,52,18,.18)}}
.scene{{position:absolute;inset:0;opacity:0;z-index:5}}
.title{{position:absolute;font-family:Cond,sans-serif;color:#201713;letter-spacing:1px;text-align:center;line-height:1.05;
text-shadow:0 3px 0 rgba(249,115,22,.28);z-index:20}}
.t2{{color:#EA580C}}
.visual{{position:absolute;z-index:10}}
.vsvg{{width:100%;height:100%}}
.obj,.bdg,.ring{{transform-box:fill-box;transform-origin:center}}
.vlabel{{position:absolute;left:0;right:0;text-align:center;z-index:20;font-family:SansB;font-size:36px;letter-spacing:4px}}
.vlabel::before,.vlabel::after{{content:"";display:inline-block;width:120px;height:4px;background:currentColor;vertical-align:middle;margin:0 26px;opacity:.7}}
.caption{{position:absolute;left:0;right:0;text-align:center;z-index:40}}
.caption span{{display:inline-block;background:#201713;border:3px solid #EA580C;color:#FFFFFF;
font-family:SansB;line-height:1.32;padding:18px 42px;border-radius:28px;max-width:{'940px' if portrait else '1500px'};box-shadow:0 16px 34px rgba(32,23,19,.30)}}
.caption b{{color:#FDE047}}
.dbar{{flex:1;border-radius:10px 10px 0 0;opacity:.26}}
{css_layout}</style></head><body>
<div id="root" data-style="cream" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
<div id="progress"></div><div id="badge"><i></i>AIVI DARKNET</div><div id="topic">{html.escape(topic)}</div>
<div id="deco">{bars}</div>
{chr(10).join(secs)}
</div>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.fromTo("#progress",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);
{chr(10).join(tl)}
window.__timelines["main"]=tl;tl.seek(0);
</script></body></html>'''
    old = os.path.join(d, 'index-old-layout.html')
    if not os.path.exists(old):
        shutil.copy(os.path.join(d, 'index.html'), old)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
    json.dump(kinds, open(os.path.join(d, 'kinds.json'), 'w'))
    if os.path.exists(os.path.join(d, 'scenes.json')):
        try:
            sj = json.load(open(os.path.join(d, 'scenes.json')))
            if isinstance(sj, list):
                for entry, k in zip(sj, kinds):
                    if isinstance(entry, dict): entry['kind'] = k
                json.dump(sj, open(os.path.join(d, 'scenes.json'), 'w'), ensure_ascii=False, indent=1)
        except Exception as e:
            print('scenes.json update skip:', e)
    print(name, 'scenes', len(scenes), 'total', total, 'kinds max repeat', max(Counter(kinds).values()), 'objects', dict(used))

if __name__ == '__main__':
    build(sys.argv[1])
