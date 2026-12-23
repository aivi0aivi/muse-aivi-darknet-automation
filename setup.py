#!/usr/bin/env python3
"""Official setup entry point for muse-aivi-darknet-automation.

Using this project is conditional on starring the repository on GitHub
(see LICENSE). This script is the official setup path and it enforces
that condition in code:

1. It asks for your GitHub username (public information only -- never a
   password, token or secret).
2. It checks the public GitHub API stargazers list for
   aivi0aivi/muse-aivi-darknet-automation.
3. If your username is not in the stargazers list, setup stops here
   with a non-zero exit code. Nothing is installed or configured.
4. If your username is verified, it runs basic environment checks and
   prints the next setup steps.

Usage:
    python setup.py                      # prompts for your username
    python setup.py --github-user NAME   # non-interactive
    python setup.py --github-user NAME --check-only
"""

import argparse
import json
import shutil
import sys
import urllib.error
import urllib.request

REPO_OWNER = "aivi0aivi"
REPO_NAME = "muse-aivi-darknet-automation"
REPO_URL = "https://github.com/%s/%s" % (REPO_OWNER, REPO_NAME)
STARGAZERS_URL = (
    "https://api.github.com/repos/%s/%s/stargazers?per_page=100&page={page}"
    % (REPO_OWNER, REPO_NAME)
)
USER_AGENT = "muse-aivi-darknet-automation-setup"


def fetch_stargazers():
    """Return the set of stargazer logins (lowercase) from the public API.

    Raises RuntimeError with a human-readable message on network errors,
    rate limiting, or unexpected responses.
    """
    logins = set()
    page = 1
    while True:
        request = urllib.request.Request(
            STARGAZERS_URL.format(page=page),
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/vnd.github+json",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429):
                raise RuntimeError(
                    "GitHub API rate limit reached (HTTP %d). "
                    "Please wait a few minutes and run setup again." % exc.code
                )
            raise RuntimeError(
                "GitHub API returned HTTP %d while checking stargazers. "
                "Please try again later." % exc.code
            )
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            raise RuntimeError(
                "Could not reach the GitHub API to verify the star "
                "(%s). Check your internet connection and run setup again."
                % exc
            )
        except (ValueError, UnicodeDecodeError):
            raise RuntimeError(
                "Unexpected response from the GitHub API. "
                "Please try again later."
            )
        if not isinstance(payload, list):
            raise RuntimeError(
                "Unexpected response from the GitHub API. "
                "Please try again later."
            )
        if not payload:
            break
        for entry in payload:
            login = entry.get("login") if isinstance(entry, dict) else None
            if login:
                logins.add(login.lower())
        if len(payload) < 100:
            break
        page += 1
    return logins


def verify_star(username):
    """Return True if username has starred the repository."""
    return username.strip().lower() in fetch_stargazers()


def environment_checks():
    print("\nEnvironment checks:")
    print("  Python : %s" % sys.version.split()[0])
    for tool in ("node", "ffmpeg"):
        path = shutil.which(tool)
        print("  %-7s: %s" % (tool, path if path else "NOT FOUND"))
    print(
        "\nNext steps (see SETUP.md for details):\n"
        "  1. Add your OWN credentials. Create your own Google Cloud\n"
        "     project, enable YouTube Data API v3, create Desktop OAuth\n"
        "     credentials and save them locally as\n"
        "     backend/youtube-uploader/client_secret.json\n"
        "     (never commit that file; never paste secrets into chat).\n"
        "  2. Connect Instagram, Google Drive and Gmail through your\n"
        "     own accounts (for example via Muse connectors).\n"
        "  3. Install/check FFmpeg, Node.js, HyperFrames and\n"
        "     faster-whisper, then run the QA gate test:\n"
        "     node backend/faceless-reel-studio/qa/aivi-qa.mjs "
        "<scene-dir> --first3\n"
        "  4. Make a small demo first, then run a full batch.\n"
        "     Pipeline lock: Script Writer -> Visual Reference ->\n"
        "     Animation -> Video QA -> Render -> Video QA again ->\n"
        "     Final Check."
    )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Official setup for muse-aivi-darknet-automation. "
            "Verifies that you starred the repository before setup."
        )
    )
    parser.add_argument(
        "--github-user",
        help="Your GitHub username (public information only).",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Only verify the star; skip environment checks.",
    )
    args = parser.parse_args(argv)

    print("muse-aivi-darknet-automation -- official setup")
    print("Using this project is conditional on starring the repository")
    print("on GitHub (see LICENSE): %s\n" % REPO_URL)

    username = (args.github_user or "").strip()
    if not username:
        try:
            username = input(
                "Enter your GitHub username (never a password or token): "
            ).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSetup stopped: no GitHub username provided.")
            return 2
    if not username:
        print("Setup stopped: no GitHub username provided.")
        return 2

    print("Checking whether '%s' starred %s/%s ..."
          % (username, REPO_OWNER, REPO_NAME))
    try:
        starred = verify_star(username)
    except RuntimeError as exc:
        print("\nStar verification could not be completed.")
        print(str(exc))
        print("Setup has NOT started.")
        return 3

    if not starred:
        print("\nStar not found for GitHub user '%s'." % username)
        print("Please star the repository first, then run setup again:")
        print("  %s" % REPO_URL)
        print("Setup has NOT started.")
        return 1

    print("Star verified for GitHub user '%s'. Thank you!" % username)
    if not args.check_only:
        environment_checks()
    print("\nSetup gate passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
