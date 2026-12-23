# muse-aivi-darknet-automation

The complete AIVI DARKNET project code — backend, frontend, scripts and docs.
AIVI DARKNET is a cyber-security teaching community. This repository contains
the automation system used to research, script, animate, quality-check and
publish its videos and reels.

**Channels:** YouTube long videos @AIVIDARKNET · Shorts @AIVI-DARKNET-ETHICAL ·
Instagram @aivi0aivi

> **Add your own credentials.** This repository contains **no secrets** — no
> passwords, API keys, tokens or OAuth credentials. If you want to run this
> system yourself, you must create and add **your own** credentials (for
> example your own Google Cloud `client_secret.json` for the YouTube
> uploader). See [SETUP.md](SETUP.md) and [SECURITY.md](SECURITY.md).

> **Language note.** Documentation, setup instructions and code-facing text
> in this repository are in English. The example video scripts, subtitles,
> narration/TTS text and channel copy are intentionally kept in Hinglish
> (Roman Hindi mixed with English, with some Devanagari TTS text), because
> that is the content language of the AIVI DARKNET channels.

## Screenshots

### AIVI Uploader Workspace — connected accounts

![AIVI Uploader Workspace connected social accounts screen](docs/images/uploader-connected-accounts.png)

*YouTube Shorts, YouTube Long and Instagram accounts connected in one place.
Only public channel handles and status are shown — no credentials.*

### AIVI Uploader Workspace — upload dashboard

![AIVI Uploader Workspace upload dashboard and board](docs/images/uploader-dashboard.png)

*The upload board: ready, scheduled and uploaded items across YouTube
Shorts, YouTube Long and Instagram, with Final Check approval status.*

## Folder structure

```
backend/
  faceless-reel-studio/     Video production backend — pipeline scripts,
                            render queue scripts, the pre-render QA gate
                            (qa/aivi-qa.mjs), and the scene code for every
                            video (scenes/<video>/build.py, index.html,
                            timings.json, ...)
  youtube-uploader/         Our own YouTube Data API v3 uploader
                            (upload.py, auth_manual.py) — no third-party
                            upload service is used
frontend/
  aivi-team/                AIVI Team GUI (index.html) — team status,
                            production board and Editing Studio
  aivi-uploader-workspace/  Uploader Workspace app — client/ (React +
                            TypeScript), server/ (actions + schema),
                            drizzle/ (SQL migrations)
docs/                       Scripts, upload packs, the style guide
                            (AIVI-Motion-Graphics-Style.md), the team brief
                            (AIVI-Growth-Crew/AIVI-Brief.md), the work queue,
                            growth plans and business packs
scripts/                    Batch runner shell/Python scripts
skills/                     agent_content_production skill definition
```

## How to run

### Video studio (`backend/faceless-reel-studio`)
- Requirements: Python 3, FFmpeg, Node.js, HyperFrames
  (`npx hyperframes`), faster-whisper (for captions)
- Each video's scene code lives in `scenes/<video-name>/` — `build.py`
  builds the composition, `index.html` holds the animated scenes
- Always run the QA gate before rendering:
  `node qa/aivi-qa.mjs <scene-dir> [--width W --height H] [--first3]`
  Exit code 0 = PASS, 1 = FAIL (do not render, fix first)
- Style and voice rules: see `docs/AIVI-Motion-Graphics-Style.md` and
  `docs/AIVI-Voice-Profile-v3.md`

### YouTube uploader (`backend/youtube-uploader`)
- Requirements: Python 3, `google-api-python-client`,
  `google-auth-oauthlib`
- Create your own Google Cloud desktop credentials and place them at
  `backend/youtube-uploader/client_secret.json`
  (format: `client_secret.example.json`)
- First login: `python upload.py --auth`
- Dry run: `python upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"`
- Scheduled upload: add `--publish-at "2026-12-22T19:30:00+05:30"`
- Full guide: `docs/AIVI-Apna-YouTube-Uploader-Guide.md`

### Frontend
- `frontend/aivi-team/index.html` — open directly in a browser
- `frontend/aivi-uploader-workspace/` — see its `package.json`;
  client in `client/src/`, server in `server/src/`, DB schema in
  `drizzle/`

## Secrets — never commit them

These files are **not** in this repository and must never be pushed
(`.gitignore` blocks them):
- `client_secret.json`, `token.json`, `token_main.json` (YouTube OAuth)
- `.env` files, API keys, passwords, cookies
- Large media files (video/audio/frames) — those live on Drive

On a new machine, create your credentials again from Google Cloud.
They are intentionally not available from this repository.
