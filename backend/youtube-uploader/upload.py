#!/usr/bin/env python3
"""
AIVI apna YouTube uploader — YouTube Data API v3 (official), koi third party nahi.

Use:
  # Pehli baar login (browser khulega, apne Google account se permission do):
  python upload.py --auth

  # Dry-run (asal upload NAHI hoga, sirf plan dikhega):
  python upload.py --dry-run --video video.mp4 --title "Title" --description "Desc"

  # Asal upload, abhi public:
  python upload.py --video video.mp4 --title "Title" --description-file desc.txt \
      --tags "cyber security,hindi,shorts" --thumbnail thumb.jpg

  # Schedule: 7:30 PM IST par public (video pehle private rahega, time par public):
  python upload.py --video video.mp4 --title "Title" --description-file desc.txt \
      --publish-at "2026-12-22T19:30:00+05:30"

Files:
  client_secret.json  -> Google Cloud se download ki gayi desktop credentials (tum laoge)
  token.json          -> pehle login ke baad khud banta hai (permission ka token)
  Dono files secret hain — kisi ko mat bhejna, chat mein mat dalna.
"""
import argparse
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
CLIENT_SECRET = os.path.join(BASE, "client_secret.json")
TOKEN_FILE = os.path.join(BASE, "token.json")
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube"]


def get_credentials(token_file=None):
    """Saved token use karo, expire ho toh refresh, na ho toh browser login."""
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    token_file = token_file or TOKEN_FILE
    creds = None
    if os.path.exists(token_file):
        creds = Credentials.from_authorized_user_file(token_file, SCOPES)
    if creds and creds.valid:
        return creds
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        if not os.path.exists(CLIENT_SECRET):
            sys.exit("client_secret.json nahi mili. Pehle guide ke steps se "
                     "Google Cloud se credentials download karke is folder mein rakho:\n" + BASE)
        flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
        creds = flow.run_local_server(port=0)
    with open(token_file, "w") as f:
        f.write(creds.to_json())
    os.chmod(token_file, 0o600)
    return creds


def authorized_http(creds):
    """Proxy-aware HTTP transport (is environment mein seedha httplib2 SSL fail karta hai)."""
    import httplib2
    import google_auth_httplib2
    from urllib.parse import urlparse

    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    ca = os.environ.get("SSL_CERT_FILE") or os.environ.get("REQUESTS_CA_BUNDLE")
    kwargs = {"ca_certs": ca} if ca and os.path.exists(ca) else {}
    http = httplib2.Http(**kwargs)
    if proxy:
        u = urlparse(proxy)
        if u.hostname and u.port:
            http = httplib2.Http(proxy_info=httplib2.ProxyInfo(
                httplib2.socks.PROXY_TYPE_HTTP, u.hostname, u.port), **kwargs)
    return google_auth_httplib2.AuthorizedHttp(creds, http=http)


def build_body(args):
    status = {
        "privacyStatus": "private" if args.publish_at else args.privacy,
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": True,  # AI voice/video disclosure
    }
    if args.publish_at:
        status["publishAt"] = args.publish_at
    return {
        "snippet": {
            "title": args.title[:100],
            "description": args.description,
            "tags": [t.strip() for t in args.tags.split(",") if t.strip()],
            "categoryId": "27",          # Education
            "defaultLanguage": "hi",
            "defaultAudioLanguage": "hi",
        },
        "status": status,
    }


def main():
    p = argparse.ArgumentParser(description="AIVI YouTube uploader (official API)")
    p.add_argument("--auth", action="store_true", help="sirf login/permission karo")
    p.add_argument("--dry-run", action="store_true", help="asal upload nahi, sirf plan")
    p.add_argument("--video")
    p.add_argument("--title", default="")
    p.add_argument("--description", default="")
    p.add_argument("--description-file")
    p.add_argument("--tags", default="cyber security,ethical hacking,hindi,shorts,aivi darknet")
    p.add_argument("--thumbnail")
    p.add_argument("--privacy", choices=["public", "unlisted", "private"], default="public")
    p.add_argument("--publish-at", help="ISO time, jaise 2026-12-22T19:30:00+05:30")
    p.add_argument("--token", default=TOKEN_FILE,
                   help="token file path (Shorts: token.json, main long: token_main.json)")
    args = p.parse_args()

    if args.description_file:
        with open(args.description_file, encoding="utf-8") as f:
            args.description = f.read().strip()

    if args.auth:
        get_credentials(args.token)
        print("Login ho gaya, token save ho gaya. Ab upload chal sakta hai.")
        return

    if not args.video or not args.title:
        p.error("--video aur --title zaroori hain")
    if not os.path.exists(args.video):
        sys.exit("Video file nahi mili: " + args.video)

    body = build_body(args)

    if args.dry_run:
        print("DRY-RUN — asal upload NAHI hua. Plan ye hai:")
        print("Video:", args.video, f"({os.path.getsize(args.video)/1e6:.1f} MB)")
        print(json.dumps(body, ensure_ascii=False, indent=2))
        if args.thumbnail:
            print("Thumbnail:", args.thumbnail)
        return

    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    youtube = build("youtube", "v3", http=authorized_http(get_credentials(args.token)))
    media = MediaFileUpload(args.video, chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"Upload {int(status.progress() * 100)}% ...")
    video_id = response["id"]
    print("Upload ho gaya! Video ID:", video_id)
    print("Link: https://www.youtube.com/watch?v=" + video_id)

    if args.thumbnail and os.path.exists(args.thumbnail):
        youtube.thumbnails().set(videoId=video_id,
                                 media_body=MediaFileUpload(args.thumbnail)).execute()
        print("Thumbnail lag gaya.")

    with open(os.path.join(BASE, "uploaded-log.txt"), "a", encoding="utf-8") as f:
        f.write(f"{video_id}\t{args.title}\t{args.publish_at or args.privacy}\n")


if __name__ == "__main__":
    main()
