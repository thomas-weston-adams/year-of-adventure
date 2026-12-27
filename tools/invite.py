#!/usr/bin/env python3
"""Make a personal invite link. The note travels inside the link.

    python3 tools/invite.py note.json

note.json:
    {
      "to": "Ron",
      "note": "First paragraph.\n\nSecond paragraph.",
      "ask": "Fries at Five Guys and a coffee"
    }

"to" greets them and fills in their name on the form. "ask" (optional)
starts their request for them. Keep note.json out of the repo: the site's
code is public, and these notes are personal.
"""
import base64, json, sys, zlib

SITE = "https://thomas-weston-adams.github.io/year-of-adventure/"

invite = json.load(open(sys.argv[1], encoding="utf-8"))
raw = json.dumps(invite, ensure_ascii=False, separators=(",", ":")).encode()
packer = zlib.compressobj(9, zlib.DEFLATED, -15)  # raw deflate, what the page's "deflate-raw" reads
data = base64.urlsafe_b64encode(packer.compress(raw) + packer.flush()).rstrip(b"=").decode()
print(f"{SITE}#to={data}")
