#!/usr/bin/env python3
"""Environment check for muse-aivi-darknet-automation.

This script only checks that the basic tools are present
(Python, Node.js, FFmpeg) and prints the next setup steps.
It installs nothing, asks for no username, password, token
or secret, and makes no network calls.

Usage:
    python setup.py
"""

import shutil
import sys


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
        "     (never commit that file; never paste secrets into chat;\n"
        "     add your own Google account as an OAuth test user or\n"
        "     Google will block the login -- see SETUP.md section 1).\n"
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


def main():
    print("muse-aivi-darknet-automation -- environment check")
    environment_checks()
    print("\nDone. Follow SETUP.md to finish setting up.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
