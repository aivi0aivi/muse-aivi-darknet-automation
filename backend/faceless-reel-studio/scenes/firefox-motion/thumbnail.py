# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
W,H = 1280,720
img = Image.new('RGB',(W,H),(255,246,233))
d = ImageDraw.Draw(img,'RGBA')
# decor dashed circles
for (cx,cy,r) in [(1180,80,240),(60,700,190)]:
    for a in range(0,360,12):
        import math
        x1=cx+r*math.cos(math.radians(a)); y1=cy+r*math.sin(math.radians(a))
        x2=cx+r*math.cos(math.radians(a+6)); y2=cy+r*math.sin(math.radians(a+6))
        d.line([x1,y1,x2,y2],fill=(245,201,123),width=6)
cond = lambda s: ImageFont.truetype('fonts/NotoSansDisplay-CondensedBold.ttf',s)
serif = lambda s: ImageFont.truetype('fonts/NotoSerifDisplay-Italic.ttf',s)
sansb = lambda s: ImageFont.truetype('fonts/NotoSans-Bold.ttf',s)
# badge
d.ellipse([52,44,82,74],fill=(249,115,22))
d.text((98,40),"AIVI DARKNET",font=sansb(34),fill=(31,27,22))
# text left
d.text((56,150),"socho zara…",font=serif(64),fill=(180,83,9))
d.text((52,225),"BANK",font=cond(168),fill=(31,27,22))
d.text((52,390),"SUPPORT?",font=cond(168),fill=(249,115,22))
# pill
d.rounded_rectangle([56,612,560,682],radius=35,fill=(239,68,68))
d.text((92,626),"EXTENSION = JAAL!",font=sansb(42),fill=(255,255,255))
# card right (tilted)
card = Image.new('RGBA',(470,540),(0,0,0,0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([10,10,460,530],radius=42,fill=(255,255,255,255))
cd.text((235,60),"📞",font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109),anchor='ma',embedded_color=True)
cd.text((235,215),"FAKE SUPPORT CALL",font=sansb(40),fill=(31,27,22),anchor='ma')
cd.text((235,275),"“bas ye extension",font=serif(44),fill=(107,91,69),anchor='ma')
cd.text((235,330),"install kar do”",font=serif(44),fill=(107,91,69),anchor='ma')
cd.rounded_rectangle([85,420,385,492],radius=36,fill=(249,115,22))
cd.text((235,436),"INSTALL?",font=sansb(40),fill=(255,255,255),anchor='ma')
card = card.rotate(4,expand=True,resample=Image.BICUBIC)
img.paste(card,(740,95),card)
img.save('/home/hatch/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Long-Firefox-Extension-Bank-Support-Scam-Thumbnail.jpg',quality=92)
print("thumbnail saved")
