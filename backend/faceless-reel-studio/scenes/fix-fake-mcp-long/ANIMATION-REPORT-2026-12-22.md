# Agent: Animation report — Fake MCP Long fix (22 Dec 2026)

## Kya mila
- Queue padhi. `scenes/fix-fake-mcp-long/index.html` qa_layout_fix se rebuild tha (86 scene, 389.41s), QA first-3 PASS tha, lekin frame dekhne par visual ab bhi chhota central icon tha (1200x330 box mein SVG meet se ~412px chauda) — full-frame nahi, wahi REJECTED wali galti.

## Kya fix kiya
- `qa_layout_fix.py` (backup: qa_layout_fix.py.bak-animation) landscape branch:
  - Visual band 1800x446 (left 60, top 258) — poora frame chauda neon environment: side columns, floor grid, particles, corner brackets, ghumta ellipse ring, har scene deterministic alag.
  - Beech EK bada word-related object ~446px uncha (scale 0.54), badge upar-dahine.
  - Title top 108 (topic pill se overlap khatam), 2-line title max 70px taaki visual se na takraye; 1-line 104px.
  - Subtitle top 720px = 66.7% (65-72 band), key word peela, label alag band (656px), footer "CYBER SECURITY • HINDI MEIN" 0 baar (grep verify).
  - Portrait (Shorts/reels) branch bilkul nahi chhua.
- `python3 qa_layout_fix.py fix-fake-mcp-long` se composition regenerate. Script/audio/timings/title/caption wahi purane. Ek kind max 2 baar (kinds.json), 53 alag objects.

## Check (khud dekha)
- QA first-3: pehle FAIL (title/topic 9px overlap) -> fix -> PASS. Full QA: **86/86 PASS** (qa-full-2026-12-22.txt).
- Pehle 3 frame aankh se dekhe (frames-animation-check/t3.2.png, t8.7.png, t13.9.png):
  1. CRYPTO CHORI! — bada wallet + warning badge, subtitle "AI ko tool" peela.
  2. NAYA HELPER TOOL — bada AI robot, subtitle key word peela.
  3. GITHUB PAR MILA — wallet (crypto exchange), arrow badge.
  Teeno: title poora, kata/overlap nahi; visual full-frame; subtitle saaf band; footer nahi; duplicate text nahi.

## Files ready (Agent: Render ke liye)
- scenes/fix-fake-mcp-long/index.html (naya composition, render-ready)
- scenes/fix-fake-mcp-long/VISUAL-PLAN.md (86 scene: title/subtitle/visual kind/label)
- scenes/fix-fake-mcp-long/kinds.json, qa-full-2026-12-22.txt, frames-animation-check/
- Render queue (fix_queue2.sh) fake-mcp-long par current index.html hi render karegi — html stage dobara mat chalana warna purana mockup wapas aayega.

## Dhyaan
- Cisco Long (fix-cisco-long) abhi purane chhote-visual layout par hai; uska render fake-mcp ke baad queue mein hai. Render se pehle `python3 qa_layout_fix.py fix-cisco-long` + QA zaroor chalao, warna wahi galti repeat hogi.
- Final Check APPROVED bina final nahi; ye sirf composition ready hai, render/QA/Final Check baki.
