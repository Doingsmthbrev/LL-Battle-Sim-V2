#!/usr/bin/env python3
"""Fetch official Loomian menu sprites through the Loomian Legacy Wiki MediaWiki API."""
import json, os, re, sys, time
from pathlib import Path
from urllib.parse import quote
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "loomians.json"
OUT = ROOT / "sprites"
API = "https://loomian-legacy.fandom.com/api.php"
SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "LL-Battle-Sim-SpriteCollector/1.0 (fan simulator asset indexing; contact via repository issues)"
})
OUT.mkdir(parents=True, exist_ok=True)

def slugify(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

def api_json(params):
    response = SESSION.get(API, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

def image_url_for(name):
    # Menu sprites are published on the wiki as File:<Loomian>-menu.png.
    title = f"File:{name}-menu.png"
    payload = api_json({
        "action": "query", "format": "json", "formatversion": 2,
        "titles": title, "prop": "imageinfo", "iiprop": "url"
    })
    pages = payload.get("query", {}).get("pages", [])
    if not pages or "imageinfo" not in pages[0]:
        return None, title
    return pages[0]["imageinfo"][0]["url"], title

def main():
    loomians = json.loads(DATA.read_text(encoding="utf-8"))
    manifest = []
    missing = []
    total = len(loomians)
    for index, row in enumerate(loomians, start=1):
        name = row[0] if isinstance(row, list) else row.get("name")
        if not name:
            missing.append({"id": index, "name": None, "reason": "Invalid roster row"})
            continue
        filename = f"{index:03d}-{slugify(name)}.png"
        target = OUT / filename
        wiki_page = "https://loomian-legacy.fandom.com/wiki/" + quote(str(name).replace(" ", "_"), safe="_()'-")
        try:
            image_url, file_title = image_url_for(str(name))
            if not image_url:
                missing.append({"id": index, "name": name, "reason": f"Wiki file not found: {file_title}", "wikiPage": wiki_page})
                print(f"[{index}/{total}] MISSING {name}: {file_title}", flush=True)
                continue
            image = SESSION.get(image_url, timeout=45)
            image.raise_for_status()
            content_type = image.headers.get("Content-Type", "").lower()
            if not image.content.startswith(b"\x89PNG\r\n\x1a\n"):
                missing.append({"id": index, "name": name, "reason": f"Unexpected image payload ({content_type})", "wikiPage": wiki_page, "sourceFile": file_title})
                print(f"[{index}/{total}] INVALID IMAGE {name}", flush=True)
                continue
            target.write_bytes(image.content)
            manifest.append({
                "id": index, "name": name, "file": f"sprites/{filename}",
                "wikiPage": wiki_page, "sourceFileTitle": file_title,
                "sourceImageUrl": image_url
            })
            print(f"[{index}/{total}] downloaded {name}", flush=True)
        except Exception as exc:
            missing.append({"id": index, "name": name, "reason": str(exc), "wikiPage": wiki_page})
            print(f"[{index}/{total}] ERROR {name}: {exc}", flush=True)
        time.sleep(0.35)

    report = {
        "sourceWiki": "https://loomian-legacy.fandom.com/",
        "spriteConvention": "File:<Loomian>-menu.png",
        "totalRosterEntries": total,
        "downloaded": len(manifest),
        "missing": len(missing),
        "sprites": manifest,
        "missingEntries": missing
    }
    (OUT / "manifest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Finished: {len(manifest)}/{total} sprites downloaded; {len(missing)} missing.", flush=True)
    if not manifest:
        sys.exit("No sprites were downloaded; refusing to commit an empty sprite collection.")

if __name__ == "__main__":
    main()
