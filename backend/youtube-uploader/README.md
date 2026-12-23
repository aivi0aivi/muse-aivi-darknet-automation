# AIVI YouTube Uploader

Our own uploader, built on the official YouTube Data API v3.
No third-party upload service is used.

- `upload.py` — main script (auth, dry-run, upload, scheduled
  `publishAt`, thumbnail)
- `auth_manual.py` — manual auth helper
- `client_secret.example.json` — credential file format example

## Add your own credentials

This folder intentionally contains **no credentials**.

1. Create your own Google Cloud project and enable YouTube Data API v3.
2. Create OAuth client ID credentials (Desktop app) and download the JSON.
3. Save it here as `client_secret.json` (never commit it).
4. Install dependencies:
   `pip install google-api-python-client google-auth-oauthlib`
5. Log in once: `python upload.py --auth`
   Your personal `token.json` is created locally (never commit it).

## Usage

```bash
# Dry run (no real upload, only shows the plan)
python upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"

# Upload now
python upload.py --video video.mp4 --title "Title" \
    --description-file desc.txt --tags "cyber security,english,shorts" \
    --thumbnail thumb.jpg

# Schedule (video stays private until the publish time)
python upload.py --video video.mp4 --title "Title" \
    --description-file desc.txt --publish-at "2026-12-22T19:30:00+05:30"
```

Full setup guide: `../../SETUP.md` and
`../../docs/AIVI-Apna-YouTube-Uploader-Guide.md`.
