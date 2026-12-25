#!/usr/bin/env python3
"""Search and download CC-licensed audio (music/SFX) from Openverse. No API key needed.

Usage:
  openverse.py search "whoosh" [--type sfx|music] [--n 10]
  openverse.py get "whoosh" --out assets/sfx [--type sfx|music] [--index 0]
Downloads are logged (title, creator, license, source URL) to <out>/licenses.md.
"""
import argparse, json, os, re, sys, urllib.parse, urllib.request

API = "https://api.openverse.org/v1/audio/"
UA = {"User-Agent": "video-workspace/1.0"}
CATEGORY = {"sfx": "sound_effect", "music": "music"}


def fetch(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        if e.code == 429:
            sys.exit("Openverse anonymous limit reached (10 searches/day). Retry tomorrow, or register a free API key at api.openverse.org.")
        raise


def search(q, kind, n):
    p = {"q": q, "page_size": n, "license_type": "commercial"}
    if kind:
        p["category"] = CATEGORY[kind]
    data = json.loads(fetch(API + "?" + urllib.parse.urlencode(p)))
    return data.get("results", [])


def show(res):
    for i, r in enumerate(res):
        print(f"[{i}] {r['title']} | {r.get('creator')} | {r['license'].upper()} {r['license_version']} | {r.get('duration')}ms | {r['foreign_landing_url']}")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("cmd", choices=["search", "get"])
    a.add_argument("query")
    a.add_argument("--type", choices=list(CATEGORY))
    a.add_argument("--n", type=int, default=10)
    a.add_argument("--out", default="assets/sfx")
    a.add_argument("--index", type=int, default=0)
    o = a.parse_args()
    res = search(o.query, o.type, o.n)
    if not res:
        sys.exit("No results")
    if o.cmd == "search":
        return show(res)
    r = res[o.index]
    os.makedirs(o.out, exist_ok=True)
    ext = r.get("filetype") or "mp3"
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", r["title"]).strip("-")[:60] or r["id"]
    path = os.path.join(o.out, f"{name}.{ext}")
    with open(path, "wb") as f:
        f.write(fetch(r["url"]))
    with open(os.path.join(o.out, "licenses.md"), "a") as f:
        f.write(f"- {os.path.basename(path)}: \"{r['title']}\" by {r.get('creator')}, {r['license'].upper()} {r['license_version']}, {r['foreign_landing_url']}\n")
    print("Saved", path)


main()
