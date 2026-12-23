# Setup Guide

This repository contains code and documentation only. It contains **no
secrets**: no passwords, no API keys, no tokens, no OAuth credentials.

**Every user must add their own credentials.** Nothing in this repository
will log in to your accounts for you.

## 1. YouTube uploader credentials (add your own)

1. Go to Google Cloud Console and create your own project.
2. Enable **YouTube Data API v3** for that project.
3. Create **OAuth client ID** credentials of type **Desktop app**.
4. Download the JSON file and save it as:
   `backend/youtube-uploader/client_secret.json`
   (see `backend/youtube-uploader/client_secret.example.json` for the
   expected format — replace every `YOUR_...` value with your own).
5. Install dependencies:
   `pip install google-api-python-client google-auth-oauthlib`
6. Log in once with your own Google account:
   `python backend/youtube-uploader/upload.py --auth`
   This creates your personal `token.json` next to the script.
7. Never commit `client_secret.json` or `token*.json` — `.gitignore`
   already blocks them.

## 2. Video studio

Requirements: Python 3, FFmpeg, Node.js, HyperFrames
(`npx hyperframes`), faster-whisper for captions.

- Scene code for each video: `backend/faceless-reel-studio/scenes/<video>/`
- QA gate before every render:
  `node backend/faceless-reel-studio/qa/aivi-qa.mjs <scene-dir> [--width W --height H] [--first3]`
- Voice/TTS and any other external service keys must be your own and must
  be kept outside this repository (environment variables or local files
  covered by `.gitignore`).

## 3. Frontend

- `frontend/aivi-team/index.html` — open in a browser.
- `frontend/aivi-uploader-workspace/` — install with your package
  manager (`package.json`), client in `client/src/`, server in
  `server/src/`, database migrations in `drizzle/`. Any database file or
  account credential must be your own local copy; none is included here.

## 4. Media files

Videos, audio, frames and thumbnails are not stored in this repository.
Keep your own media in your own storage (for example Google Drive) and
point the scripts at your local paths.
