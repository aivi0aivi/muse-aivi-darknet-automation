# -*- coding: utf-8 -*-
# Vertical Short cover 1080x1920, cream premium motion graphics style
import math
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1920
img = Image.new('RGB', (W, H), (255, 246, 233))
d = ImageDraw.Draw(img, 'RGBA')
for (cx, cy, r) in [(1010, 210, 300), (40, 1560, 260), (1020, 1620, 190)]:
    for a in range(0, 360, 12):
        x1 = cx + r * math.cos(math.radians(a)); y1 = cy + r * math.sin(math.radians(a))
        x2 = cx + r * math.cos(math.radians(a + 6)); y2 = cy + r * math.sin(math.radians(a + 6))
        d.line([x1, y1, x2, y2], fill=(245, 201, 123), width=7)
cond = lambda s: ImageFont.truetype('fonts/NotoSansDisplay-CondensedBold.ttf', s)
serif = lambda s: ImageFont.truetype('fonts/NotoSerifDisplay-Italic.ttf', s)
sansb = lambda s: ImageFont.truetype('fonts/NotoSans-Bold.ttf', s)
# badge
d.ellipse([64, 70, 102, 108], fill=(249, 115, 22))
d.text((122, 64), "AIVI DARKNET", font=sansb(44), fill=(31, 27, 22))
d.rounded_rectangle([64, 150, 700, 224], radius=37, fill=(253, 230, 138))
d.text((96, 166), "SERVICENOW AI PLATFORM", font=sansb(36), fill=(180, 83, 9))
# cover text
d.text((64, 300), "socho zara…", font=serif(84), fill=(180, 83, 9))
_s = 212
while d.textlength("BINA LOGIN", font=cond(_s)) > 960:
    _s -= 4
d.text((60, 412), "BINA LOGIN", font=cond(_s), fill=(31, 27, 22))
d.text((60, 632), "CODE?", font=cond(300), fill=(239, 68, 68))
# card (tilted)
card = Image.new('RGBA', (760, 620), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([10, 10, 750, 610], radius=48, fill=(255, 255, 255, 255))
_em = Image.new('RGBA', (160, 160), (0, 0, 0, 0))
ImageDraw.Draw(_em).text((80, 10), "🔓", font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109), anchor='ma', embedded_color=True)
_em = _em.resize((300, 300), Image.LANCZOS)
card.paste(_em, (230, 30), _em)
cd.text((380, 318), "SANDBOX DEEWAAR TOOTI", font=sansb(46), fill=(31, 27, 22), anchor='ma')
cd.text((380, 384), "bina pehchan, code chal gaya", font=serif(50), fill=(107, 91, 69), anchor='ma')
cd.rounded_rectangle([180, 478, 580, 562], radius=42, fill=(249, 115, 22))
cd.text((380, 496), "SEVERITY 9.3", font=sansb(46), fill=(255, 255, 255), anchor='ma')
card = card.rotate(3, expand=True, resample=Image.BICUBIC)
img.paste(card, (140, 1010), card)
# bottom pill
d.rounded_rectangle([64, 1720, 760, 1816], radius=48, fill=(31, 27, 22))
d.text((104, 1742), "CVE-2026-138442", font=sansb(52), fill=(250, 204, 21))
out = '/home/hatch/workspace/goals/startups-ke-liye-cyber-security-business/files/AIVI-Short-ServiceNow-AI-Platform-CVE-2026-138442-Thumbnail.jpg'
img.save(out, quality=92)
print("thumbnail saved", out)
