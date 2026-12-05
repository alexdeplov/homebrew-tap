#!/usr/bin/env python3
"""Bump Casks/jellynote.rb to the newest version in the Sparkle appcast.

Usage: scripts/bump.py [--dry-run]
Exit codes: 0 = nothing to do or bumped, 1 = error. Prints "BUMPED <old> -> <new>" when the cask changed.
Only the standard library is used so it runs on any GitHub runner.
"""
import hashlib, re, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

APPCAST = "https://getjellynote.app/releases/appcast.xml"
ZIP = "https://getjellynote.app/releases/Jellynote-{v}.zip"
CASK = Path(__file__).resolve().parent.parent / "Casks" / "jellynote.rb"
SP = "{http://www.andymatuschak.org/xml-namespaces/sparkle}"
UA = {"User-Agent": "jellynote-homebrew-tap-bump/1.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)


def key(v):
    return tuple(int(x) for x in v.split("."))


def newest_version():
    root = ET.fromstring(get(APPCAST).read())
    versions = [i.findtext(SP + "shortVersionString") for i in root.iter("item")]
    versions = [v for v in versions if v and re.fullmatch(r"\d+(\.\d+)+", v)]
    if not versions:
        sys.exit("no versions in appcast")
    return max(versions, key=key)


def sha256_of(url):
    h = hashlib.sha256()
    with get(url) as r:
        while chunk := r.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def main():
    dry = "--dry-run" in sys.argv
    text = CASK.read_text()
    cur = re.search(r'^\s*version "([^"]+)"', text, re.M).group(1)
    new = newest_version()
    if key(new) <= key(cur):
        print(f"up to date ({cur})")
        return
    url = ZIP.format(v=new)
    digest = sha256_of(url)  # fails (HTTPError) if the versioned zip is not online yet: never bump early
    text = re.sub(r'(^\s*version ")[^"]+(")', rf"\g<1>{new}\g<2>", text, count=1, flags=re.M)
    text = re.sub(r'(^\s*sha256 ")[0-9a-f]{64}(")', rf"\g<1>{digest}\g<2>", text, count=1, flags=re.M)
    print(f"BUMPED {cur} -> {new} sha256 {digest}")
    if not dry:
        CASK.write_text(text)


if __name__ == "__main__":
    main()
