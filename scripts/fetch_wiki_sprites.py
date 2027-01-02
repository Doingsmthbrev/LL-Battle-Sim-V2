#!/usr/bin/env python3
"""Collect menu sprites from individual Loomian pages on the Loomian Legacy Wiki."""
import json, re, time
from pathlib import Path
from urllib.parse import quote
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "loomians.json"
OUT = ROOT / "sprites"
API = "https://loomian-legacy.fandom.com/api.php"
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "LL-Battle-Sim-SpriteCollector/1.1 (fan simulator asset indexing; contact via repository issues)"})
OUT.mkdir(parents=True, exist_ok=True)

def slugify(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")

def wiki_page_and_image(name):
    file_title = f"File:{name}-menu.png"
    response = SESSION.get(API, params={
        "action": "query", "format": "json", "formatversion": 2,
        "titles": f"{name}|{file_title}",
        "prop": "info|imageinfo", "iiprop": "url"
    }, timeout=12)
    response.raise_for_status()
    pages = response.json().get("query", {}).get("pages", [])
    page = next((p for p in pages if p.get("title", "").casefold() == name.casefold()), None)
    file_page = next((p for p in pages if p.get("title", "").casefold() == file_title.casefold()), None)
    if not page or page.get("missing") is not None:
        return None, file_title, "Individual Loomian page not found"
    if not file_page or "imageinfo" not in file_page:
        return None, file_title, "Menu sprite file not found"
    return file_page["imageinfo"][0]["url"], file_title, None

def main():
    loomians = json.loads(DATA.read_text(encoding="utf-8"))
    manifest, missing = [], []
    consecutive_api_errors = 0
    total = len(loomians)
    for index, row in enumerate(loomians, start=1):
        name = row[0] if isinstance(row, list) else row.get("name")
        if not name:
            missing.append({"id": index, "name": None, "reason": "Invalid roster row"})
            continue
        filename = f"{index:03d}-{slugify(name)}.png"
        target = OUT / filename
        wiki_page = "https://loomian-legacy.fandom.com/wiki/" + quote(str(name).replace(" ", "_"))
        try:
            image_url, file_title, error = wiki_page_and_image(str(name))
            consecutive_api_errors = 0
            if error:
                missing.append({"id": index, "name": name, "reason": error, "wikiPage": wiki_page, "sourceFileTitle": file_title})
                print(f"[{index}/{total}] MISSING {name}: {error}", flush=True)
                continue
            image = SESSION.get(image_url, timeout=20)
            image.raise_for_status()
            if not image.content.startswith(bytes.fromhex("89504e470d0a1a0a")):
                raise ValueError(f"Unexpected image payload: {image.headers.get('Content-Type', 'unknown')}")
            target.write_bytes(image.content)
            manifest.append({"id": index, "name": name, "file": f"sprites/{filename}", "wikiPage": wiki_page, "sourceFileTitle": file_title, "sourceImageUrl": image_url})
            print(f"[{index}/{total}] downloaded {name}", flush=True)
        except requests.RequestException as exc:
            consecutive_api_errors += 1
            missing.append({"id": index, "name": name, "reason": f"Request failed: {exc}", "wikiPage": wiki_page})
            print(f"[{index}/{total}] REQUEST ERROR {name}: {exc}", flush=True)
            if consecutive_api_errors >= 5:
                for rest_index, rest_row in enumerate(loomians[index:], start=index + 1):
                    rest_name = rest_row[0] if isinstance(rest_row, list) else rest_row.get("name")
                    missing.append({"id": rest_index, "name": rest_name, "reason": "Stopped after repeated wiki connection/API failures"})
                break
        except Exception as exc:
            missing.append({"id": index, "name": name, "reason": str(exc), "wikiPage": wiki_page})
            print(f"[{index}/{total}] ERROR {name}: {exc}", flush=True)
        time.sleep(0.2)

    report = {"sourceWiki": "https://loomian-legacy.fandom.com/", "retrievalMethod": "Public MediaWiki Action API; individual Loomian page and matching menu sprite queried together", "totalRosterEntries": total, "downloaded": len(manifest), "missing": len(missing), "sprites": manifest, "missingEntries": missing}
    (OUT / "manifest.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    readme = "# Loomian Legacy Wiki sprites\n\nSprites are collected from the Loomian Legacy Fandom Wiki via its public MediaWiki API. Each manifest entry records the individual Loomian wiki page and original file URL. The collector never substitutes artwork from another source; unavailable sprites are listed in missingEntries.\n\nLoomian Legacy and its characters are the property of their respective owners, including Llama Train Studio. This is an unofficial fan simulator and does not claim ownership of the artwork.\n"
    (OUT / "README.md").write_text(readme, encoding="utf-8")
    print(f"Finished: {len(manifest)}/{total} sprites downloaded; {len(missing)} missing.", flush=True)

if __name__ == "__main__":
    main()
