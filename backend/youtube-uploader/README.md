# AIVI YouTube Uploader

Apna khud ka uploader, YouTube Data API v3 (official). Koi third party nahi.

- `upload.py` — main script (auth, dry-run, upload, schedule publishAt, thumbnail)
- `.venv/` — Python libraries (google-api-python-client, google-auth-oauthlib)
- `client_secret.json` — user Google Cloud se laayega (SECRET, guide dekho)
- `token.json` — pehle login ke baad banta hai (SECRET)
- `uploaded-log.txt` — upload record

Setup guide: goal files `AIVI-Apna-YouTube-Uploader-Guide.md`
Dry-run test pass: 21 Dec 2026 (title/description/tags/category 27/language hi/made-for-kids No/AI disclosure Yes/publishAt schedule sab sahi).
Asal upload abhi nahi hua — user ke Google Cloud setup ke baad hoga.
