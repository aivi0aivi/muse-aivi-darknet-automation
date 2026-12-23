#!/usr/bin/env python3
"""Manual OAuth: the user clicks Allow in the browser, then returns the redirect URL/code.
Usage:
  .venv/bin/python auth_manual.py url          -> Shorts login link (token.json)
  .venv/bin/python auth_manual.py code <code-or-full-redirect-url>
  .venv/bin/python auth_manual.py url main     -> Main channel login link (token_main.json)
  .venv/bin/python auth_manual.py code main <code-or-full-redirect-url>
"""
import os, sys, json
from urllib.parse import urlparse, parse_qs
BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from upload import CLIENT_SECRET, TOKEN_FILE, SCOPES, authorized_http
from google_auth_oauthlib.flow import InstalledAppFlow

REDIRECT = "http://localhost:8765/"

# Target: shorts (default, token.json) or main (token_main.json) — both separate, no overwriting
TARGETS = {
    "shorts": (TOKEN_FILE, os.path.join(BASE, ".pkce.json")),
    "main": (os.path.join(BASE, "token_main.json"),
             os.path.join(BASE, ".pkce_main.json")),
}

def make_flow():
    flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
    flow.redirect_uri = REDIRECT
    return flow

if len(sys.argv) > 1 and sys.argv[1] == "url":
    target = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] in TARGETS else "shorts"
    _, pkce_file = TARGETS[target]
    flow = make_flow()
    url, _ = flow.authorization_url(access_type="offline", prompt="consent",
                                    include_granted_scopes="true")
    # Save the PKCE verifier so the code exchange can run
    with open(pkce_file, "w") as f:
        json.dump({"code_verifier": flow.code_verifier}, f)
    os.chmod(pkce_file, 0o600)
    print(url)
elif len(sys.argv) > 2 and sys.argv[1] == "code":
    args = sys.argv[2:]
    target = "shorts"
    if args and args[0] in TARGETS:
        target = args.pop(0)
    token_file, pkce_file = TARGETS[target]
    raw = args[0].strip() if args else ""
    code = raw
    if raw.startswith("http"):
        code = parse_qs(urlparse(raw).query).get("code", [""])[0]
    if not code:
        sys.exit("Code nahi mila. Poora redirect URL ya code bhejo.")
    flow = make_flow()
    with open(pkce_file) as f:
        flow.code_verifier = json.load(f)["code_verifier"]
    flow.fetch_token(code=code)
    creds = flow.credentials
    with open(token_file, "w") as f:
        f.write(creds.to_json())
    os.chmod(token_file, 0o600)
    os.remove(pkce_file)
    print("Logged in, token saved securely.")
    # Channel verify
    from googleapiclient.discovery import build
    yt = build("youtube", "v3", http=authorized_http(creds))
    r = yt.channels().list(part="snippet,statistics", mine=True).execute()
    for ch in r.get("items", []):
        s = ch["snippet"]
        print("Channel:", s.get("title"), "| handle:", s.get("customUrl"),
              "| subscribers:", ch["statistics"].get("subscriberCount"))
else:
    print(__doc__)
