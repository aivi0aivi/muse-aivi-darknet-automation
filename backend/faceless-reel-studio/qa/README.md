# AIVI QA — automatic gate before rendering

Boss order (2026-12-22): "Fix the editing properly; if it keeps getting rejected, the video will not be ready on time."
**QA FAIL = NO render.** Fix first, then run QA again; render only after PASS.
This is our own QA code — no third-party/repo code, sponsor, paid tool, MCP or edge-tts.

## Usage

```bash
# Full video check (before rendering, the final gate)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir>

# First 3 scenes self-check (a quick check before starting the render)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --first3

# Long video (16:9)
node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --width 1920 --height 1080
```

Exit code: `0` = everything PASS (render may proceed), `1` = QA FAIL, `2` = setup error.
**On non-zero, rendering stops** — put a gate like `node aivi-qa.mjs <dir> || exit 1` in the pipeline script.

## How it works

- The scene dir must contain `index.html`. Timings are looked up in this order:
  `timings.json` (starts/durs or starts/ends) → the DOM `data-start`/`data-duration` clips →
  kinds/scenes count × timeline total (approx, stated in the report).
- The time API is tried in this order: `window.renderAt(t)` → `window.__renderAt(t)` →
  `window.seek(t)` → GSAP `window.__timelines.main.seek(t)`.
  If none is found, a clear FAIL error — **never a false PASS**.
- Every scene is checked at three samples: start+0.2s (empty boundary frame), middle 45%, end 85%.
  Motion is measured middle→end (the real motion after the entrance).
- HyperFrames clip-gating is emulated: a clip with `data-start/data-duration` counts as visible
  only inside its own time window, just like in the real render.
- The scene's GSAP CDN request is served from a local copy (`vendor/gsap.min.js`, the same 3.15.0
  version the scenes ask for), so QA also runs offline. The scene file is not modified.

## Checks (on every scene frame)

Layout lock: badge/topic + big title at the top, ONE big full-frame visual in the middle,
subtitle in a separate clean band at 65–72% height, absolutely no text over text.

1. **Subtitle safe-zone** — the caption/subtitle top must be in the 65–72% band (tolerance ±2%, i.e. 63–74%).
   No subtitle found at all is also a FAIL.
2. **Text cut off by the frame** — any visible text element going outside the frame is a FAIL, named.
3. **TEXT-TEXT OVERLAP** — any two visible text elements whose boxes overlap are a FAIL
   (except parent-child nesting). Text overlapping the subtitle is reported separately
   under the name "TEXT BEHIND/OVER SUBTITLE" — this is the biggest defect.
4. **Template repeat** — from the kind/template field of `kinds.json` or `scenes.json`: one kind
   max 2 times; more is a FAIL. Missing data is also a FAIL (no render without verification).
5. **Empty visual** — at all three samples the middle visual must be present, big (≥6% of the frame),
   opacity ≥0.35, with enough painted elements/coverage inside. A visual arriving more than 0.15s
   after the scene start (entrance delay) is also a FAIL — the boundary frame looks empty
   (GitLab ~30s / Fake MCP ~300s defect, 22 Dec 2026).
6. **Animation level (real motion)** — the position/size/text/stroke-dash/clip of elements inside
   the visual must change middle→end. If the whole icon slides/floats, the relative signature does
   not change = static icon FAIL. If only opacity changes, fade-only FAIL.
   Motion like a terminal scroll, connection line draw, checklist tick or badge pop is required.
7. **3-style declaration** — `data-style="cream|dark-neon|diagram"` on root/body, or a `style.json`
   in the scene dir, is mandatory. Cream = light background, dark-neon = dark background; the
   palette match is checked too. Final Check verifies the match with the content.
8. **Footer** — the banned footer text (the two parts checked by the grep gate in the render
   scripts) found in visible text is a FAIL (including split-span/lowercase variants, banned in all three styles).
9. **Code-text leak** — visible text containing things like `{{`, `undefined`, `NaN`, `[object`, `data-d`,
   `<div` is a FAIL.

## Self-test

`self-test/` contains a page with a deliberate text-on-text overlap. QA catching it is correct:

```bash
node aivi-qa.mjs self-test   # should FAIL, exit 1
```

## Test results (2026-12-22)

Full raw output: `test-results-2026-12-22.txt`. Summary:

- Demo (`video-tools/explainer-video-test/demo`): **FAIL 3/6 scenes** — a ✖/✔ button, a big OTP
  number and a ₹0 amount were intruding behind the subtitle. The Boss's "text over text"
  complaint turned out to be completely right.
- Backlog `fix-gitlab-short`: **FAIL 24/27 scenes + template repeat**
  (photo x4, server x3, exif x7, update x8) — the panel row text sits behind the subtitle.
- `batch7-aurora-short --first3`: **FAIL 3/3** — the scene number overlaps the kicker text,
  SVG labels behind the subtitle.
- Self-test: overlap caught, exit 1. ✅

In short: QA works, and the old backlog scenes really do break the lock —
they must be fixed before render/upload; QA will stop them.

## ALL UPDATE test (22 Dec 2026, Final Check order)

- `fix-gitlab-short` full QA: **FAIL 27/27** — every scene is a static icon (0 elements changed
  inside) + visual entrance delay 0.22s + no style declaration. These same scenes were 27/27 PASS
  before; now rendering stops until real motion arrives.
- `fix-fake-mcp-long --first3`: **FAIL 3/3** — the same static + entrance delay + style issues.
- Synthetic real-motion scene (terminal lines + moving badge, data-style dark-neon):
  **PASS 3/3**, exit 0 — the PASS path is verified too.

## TIMESTAMP / SCENE-LEVEL FIX RULE — NEVER REDO THE WHOLE VIDEO (Boss, 22 Dec 2026)
Boss order: "Tell them to fix only the time duration that is being rejected; fixing just that duration means it does not have to be made again and time will not be wasted."
- Whatever timestamp/scene Final Check rejects at, the editing team (Animation/Render/Video QA, both Team A + Team B) fixes only that much time-duration — that scene/segment. The whole video is NOT rendered again.
- Fix method: fix only the rejected scene/segment composition + re-render/patch only that segment (audio/subtitle timing unchanged); the rest of the video stays exactly as it is. After patching, check the seam/join frames (no empty frame, subtitle jump or audio cut).
- QA runs at scene level: check only the rejected scene with `node ~/workspace/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> --scene <scene-number>` or `--time <seconds>`; that scene must QA PASS before the patch, then run QA once over the whole video (including template/style).
- After the fix, Final Check rechecks everything (not just the fixed part) — but production only rebuilds the rejected part, so no time is wasted.
- Exception: if the defect is spread across the whole video (wrong style, wrong voice, footer everywhere, subtitle zone wrong in every scene), Final Check can order a full rebuild, stating the reason; otherwise the default is a scene-level fix.
