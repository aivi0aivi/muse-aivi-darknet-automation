# muse-aivi-darknet-automation

AIVI DARKNET ka poora project code — backend, frontend, scripts aur docs.
Ye private repo hai taaki Boss kabhi bhi poora system dobara use/setup kar sake.

**Channels:** YouTube long @AIVIDARKNET · Shorts @AIVI-DARKNET-ETHICAL · Instagram @aivi0aivi

## Folder structure

```
backend/
  faceless-reel-studio/     Video banane ka backend — pipeline scripts, render
                            queue scripts, QA gate (qa/aivi-qa.mjs), aur har
                            video ke scenes ka code (scenes/<video>/build.py,
                            index.html, timings.json ...)
  youtube-uploader/         Apna YouTube Data API v3 uploader (upload.py,
                            auth_manual.py) — koi third-party service nahi
frontend/
  aivi-team/                AIVI Team GUI (index.html) — team status,
                            production board, Editing Studio
  aivi-uploader-workspace/  Uploader Workspace app — client/ (React/TS),
                            server/ (actions + schema), drizzle/ (SQL)
docs/                       Saare scripts, upload packs, style guide
                            (AIVI-Motion-Graphics-Style.md), brief
                            (AIVI-Growth-Crew/AIVI-Brief.md), work queue,
                            growth plans, business packs
scripts/                    Batch chalane wale shell/python scripts
skills/                     agent_content_production skill
```

## Kaise chalega

### Video studio (backend/faceless-reel-studio)
- Zaroorat: Python 3, FFmpeg, Node.js, HyperFrames (`npx hyperframes`),
  faster-whisper (captions ke liye)
- Har video ka scene code `scenes/<video-naam>/` mein hai — `build.py`
  composition banata hai, `index.html` animated scenes hain
- Render se pehle QA gate chalao:
  `node qa/aivi-qa.mjs <scene-dir> [--width W --height H] [--first3]`
  Exit 0 = PASS, 1 = FAIL (render mat karo, pehle fix karo)
- Render env (is machine par): `TMPDIR=<studio>/.tmp` aur
  `HYPERFRAMES_CACHE_DIR=/hf-cache-aivi`
- Style/voice locks: `docs/AIVI-Motion-Graphics-Style.md` aur
  `docs/AIVI-Voice-Profile-v3.md` padho — 3 style, footer kabhi nahi,
  Voice 1, Indian Hinglish copy

### YouTube uploader (backend/youtube-uploader)
- Zaroorat: Python 3, `google-api-python-client`, `google-auth-oauthlib`
- Pehle Google Cloud se desktop credentials laakar `client_secret.json`
  is folder mein rakho (format: `client_secret.example.json` dekho)
- Pehli baar login: `python upload.py --auth`
- Dry-run: `python upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"`
- Schedule upload: `--publish-at "2026-12-22T19:30:00+05:30"`
- Poori guide: `docs/AIVI-Apna-YouTube-Uploader-Guide.md`

### Frontend
- `frontend/aivi-team/index.html` — seedha browser mein khulta hai
- `frontend/aivi-uploader-workspace/` — `package.json` dekho, client
  `client/src/`, server `server/src/`, DB schema `drizzle/`

## Secrets — kabhi commit nahi

Ye files repo mein **nahi** hain aur kabhi push mat karna (`.gitignore`
inhe rokta hai):
- `client_secret.json`, `token.json`, `token_main.json` (YouTube OAuth)
- `.env` files, API keys, passwords, cookies
- Badi media files (video/audio/frames) — woh Drive par rehti hain

Nayi machine par setup karte waqt credentials khud Google Cloud se
dobara banao, repo se nahi milenge — ye jaan-boojh kar aisa hai.
