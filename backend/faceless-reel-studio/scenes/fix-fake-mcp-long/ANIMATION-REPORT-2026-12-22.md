# Agent: Animation report — Fake MCP Long fix (22 Dec 2026)

## What was found
- Queue read. `scenes/fix-fake-mcp-long/index.html` qa_layout_fix from rebuild was (86 scene, 389.41s), QA first-3 PASS was, but frame dekhne on visual now also short central icon was (1200x330 box in SVG meet from ~412px wide) — full-frame not, the same REJECTED one mistake.

## What was fixed
- `qa_layout_fix.py` (backup: qa_layout_fix.py.bak-animation) landscape branch:
 - Visual band 1800x446 (left 60, top 258) — complete frame wide neon environment: side columns, floor grid, particles, corner brackets, rotates ellipse ring, every scene deterministic different.
 - Middle ONE big word-related object ~446px tall (scale 0.54), badge upar-dahine.
 - Title top 108 (topic pill from overlap finished), 2-line title max 70px so that visual from not takraye; 1-line 104px.
 - Subtitle top 720px = 66.7% (65-72 band), key word yellow, label different band (656px), footer "CYBER SECURITY • HINDI MEIN" 0 times (grep verify).
 - Portrait (Shorts/reels) branch completely did not touch.
- `python3 qa_layout_fix.py fix-fake-mcp-long` from composition regenerate. Script/audio/timings/title/caption the same old. One kind max 2 times (kinds.json), 53 different objects.

## Check (verified first-hand)
- QA first-3: before FAIL (title/topic 9px overlap) -> fix -> PASS. Full QA: **86/86 PASS** (qa-full-2026-12-22.txt).
- Before 3 frame checked visually (frames-animation-check/t3.2.png, t8.7.png, t13.9.png):
 1. CRYPTO CHORI! — big wallet + warning badge, subtitle "AI ko tool" yellow.
 2. NAYA HELPER TOOL — big AI robot, subtitle key word yellow.
 3. GITHUB PAR MILA — wallet (crypto exchange), arrow badge.
 All three: title complete, no cut/overlap; visual full-frame; subtitle clean band; no footer; duplicate no text.

## Files ready (for Agent: Render)
- scenes/fix-fake-mcp-long/index.html (new composition, render-ready)
- scenes/fix-fake-mcp-long/VISUAL-PLAN.md (86 scene: title/subtitle/visual kind/label)
- scenes/fix-fake-mcp-long/kinds.json, qa-full-2026-12-22.txt, frames-animation-check/
- Render queue (fix_queue2.sh) fake-mcp-long on current index.html render karegi — html stage do not run again otherwise old mockup wapas aayega.

## Attention
- Cisco Long (fix-cisco-long) now old small-visual layout is on; its render fake-mcp after queue is in. Render before `python3 qa_layout_fix.py fix-cisco-long` + QA certainly run, otherwise the same mistake repeat will be.
- Final Check APPROVED without final not; this only composition is ready, render/QA/Final Check remaining.
