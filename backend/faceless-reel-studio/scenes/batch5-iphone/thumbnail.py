# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import math
W,H=1080,1920
img=Image.new('RGB',(W,H),(255,246,233)); d=ImageDraw.Draw(img,'RGBA')
for (cx,cy,r) in [(1020,140,300),(40,1780,240)]:
    for a in range(0,360,12):
        x1=cx+r*math.cos(math.radians(a)); y1=cy+r*math.sin(math.radians(a))
        x2=cx+r*math.cos(math.radians(a+6)); y2=cy+r*math.sin(math.radians(a+6))
        d.line([x1,y1,x2,y2],fill=(245,201,123),width=7)
cond=lambda s: ImageFont.truetype('fonts/NotoSansDisplay-CondensedBold.ttf',s)
serif=lambda s: ImageFont.truetype('fonts/NotoSerifDisplay-Italic.ttf',s)
sansb=lambda s: ImageFont.truetype('fonts/NotoSans-Bold.ttf',s)
d.ellipse([64,64,100,100],fill=(249,115,22))
d.text((118,58),"AIVI DARKNET",font=sansb(42),fill=(31,27,22))
d.rounded_rectangle([64,150,520,228],radius=39,fill=(253,230,138))
d.text((102,166),"IPHONE PRIVACY",font=sansb(40),fill=(180,83,9))
d.text((64,310),"socho zara…",font=serif(84),fill=(180,83,9))
d.text((60,430),"PRIVACY ON,",font=cond(172),fill=(31,27,22))
d.text((60,625),"IP LEAK?",font=cond(240),fill=(239,68,68))
# phone card
card=Image.new('RGBA',(760,640),(0,0,0,0)); cd=ImageDraw.Draw(card)
cd.rounded_rectangle([10,10,750,630],radius=48,fill=(255,255,255,255))
cd.text((380,55),"📱",font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109),anchor='ma',embedded_color=True)
cd.text((380,260),"PRIVATE RELAY ON",font=sansb(52),fill=(31,27,22),anchor='ma')
cd.text((380,335),"phir bhi real IP bahar",font=serif(54),fill=(107,91,69),anchor='ma')
cd.rounded_rectangle([170,450,590,545],radius=48,fill=(239,68,68))
cd.text((380,472),"REAL IP LEAK!",font=sansb(50),fill=(255,255,255),anchor='ma')
card=card.rotate(3,expand=True,resample=Image.BICUBIC)
img.paste(card,(150,930),card)
d.rounded_rectangle([64,1660,760,1760],radius=50,fill=(249,115,22))
d.text((112,1684),"iOS 27.3 BUG",font=sansb(54),fill=(255,255,255))
out='/home/hatch/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Short-iPhone-Private-Relay-IP-Leak-Thumbnail.jpg'
img.save(out,quality=92); print(out)
