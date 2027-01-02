#!/usr/bin/env python3
"""Collect permitted Loomian menu sprite variants from the public wiki API."""
import json, re, time
from pathlib import Path
from urllib.parse import quote
import requests

ROOT = Path(__file__).resolve().parents[1]
DATA, OUT = ROOT / "data/loomians.json", ROOT / "sprites"
MANIFEST = OUT / "manifest.json"
API = "https://loomian-legacy.fandom.com/api.php"
S = requests.Session()
S.headers["User-Agent"] = "LL-Battle-Sim-SpriteCollector/2.0 (fan simulator asset indexing)"
OUT.mkdir(parents=True, exist_ok=True)

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def image_for(title):
    r = S.get(API, params={"action":"query","format":"json","formatversion":2,
        "titles":"File:"+title,"prop":"imageinfo","iiprop":"url"}, timeout=20)
    r.raise_for_status()
    page = r.json().get("query",{}).get("pages",[{}])[0]
    info = page.get("imageinfo")
    return (info[0]["url"], page.get("title", "File:"+title)) if info else (None, page.get("title", "File:"+title))

def page_images(name):
    """Return image titles used by this Loomian's individual wiki page."""
    title = str(name).replace(" ", "_")
    r = S.get(API, params={"action":"query","format":"json","formatversion":2,
        "titles":title,"prop":"images","imlimit":"max"}, timeout=20)
    r.raise_for_status()
    pages = r.json().get("query",{}).get("pages",[])
    return [x.get("title","") for x in (pages[0].get("images",[]) if pages else [])]

def page_fallback(name, variant, titles):
    """Conservatively match an allowed variant among files used on the individual page."""
    low = str(name).lower()
    candidates = []
    for title in titles:
        stem = title.rsplit(":",1)[-1].lower()
        if not stem.endswith((".png",".webp",".gif")) or low not in stem:
            continue
        alpha = "alpha" in stem
        gamma = "gamma" in stem
        halloween = any(k in stem for k in ("halloween","vampire","spooky"))
        event = any(k in stem for k in ("holiday","festive","christmas","valentine","easter","rainbow"))
        if variant == "alpha" and not alpha: continue
        if variant == "gamma" and not gamma: continue
        if variant == "halloween" and not halloween: continue
        if variant == "base" and (alpha or gamma or halloween or event): continue
        candidates.append(((0 if "menu" in stem else 1, len(stem)), title))
    return sorted(candidates)[0][1] if candidates else None

def save_image(url, path_without_ext):
    r = S.get(url, timeout=30); r.raise_for_status()
    data = r.content
    if data.startswith(bytes.fromhex("89504e470d0a1a0a")): ext=".png"
    elif data.startswith(bytes.fromhex("52494646")) and data[8:12] == b"WEBP": ext=".webp"
    elif data.startswith(bytes.fromhex("474946383761")) or data.startswith(bytes.fromhex("474946383961")): ext=".gif"
    else: raise ValueError("Unsupported image payload: "+r.headers.get("Content-Type","unknown"))
    path = path_without_ext.with_suffix(ext)
    path.write_bytes(data)
    return path, ext

def main():
    roster=json.loads(DATA.read_text(encoding="utf-8"))
    saved=[]; missing=[]; total=len(roster)
    previous=[]
    try:
        previous=json.loads(MANIFEST.read_text(encoding="utf-8")).get("sprites",[])
    except (OSError, ValueError):
        previous=[]
    # The menu-sprite index pages contain additional gallery entries beyond individual Loomian pages.
    blog_titles=[]
    for blog in ("User_blog:SkeleNumber/Loomian_Menu_Sprites:_Continued",
                 "User_blog:Donut5162/Loomian_Menu_Sprites"):
        try:
            blog_titles.extend(page_images(blog))
        except requests.RequestException as e:
            print(f"Sprite index unavailable ({blog}): {e}",flush=True)
    for i,row in enumerate(roster,1):
        name=row[0] if isinstance(row,list) else row.get("name")
        if not name:
            missing.append({"id":i,"reason":"Invalid roster row"}); continue
        page="https://loomian-legacy.fandom.com/wiki/"+quote(str(name).replace(" ","_"))
        variants=[
            ("base",[f"{name}-menu.png",f"{name}.png"]),
            ("alpha",[f"{name}-Alpha-menu.png",f"{name}-Alpha.png"]),
            ("gamma",[f"{name}-Gamma-menu.png",f"{name}-Gamma.png"]),
            ("halloween",[f"{name}-Halloween-menu.png",f"{name} (Halloween)-menu.png",f"{name}-Vampire-menu.png"])
        ]
        try:
            listed_titles = page_images(name) + blog_titles
        except requests.RequestException as e:
            listed_titles = []
            print(f"[{i}/{total}] {name}: page image listing failed: {e}",flush=True)
        for variant,candidates in variants:
            found=False; errors=[]
            fallback = page_fallback(name, variant, listed_titles)
            ordered = list(candidates) + ([fallback] if fallback and fallback not in candidates else [])
            for title in ordered:
                try:
                    url,actual=image_for(title)
                    if not url: continue
                    path,ext=save_image(url,OUT/f"{i:03d}-{slug(name)}-{variant}")
                    saved.append({"id":i,"name":name,"variant":variant,"file":str(path.relative_to(ROOT)),
                        "wikiPage":page,"sourceFileTitle":actual,"sourceImageUrl":url})
                    print(f"[{i}/{total}] {name} {variant}: saved ({actual})",flush=True)
                    found=True; break
                except requests.RequestException as e:
                    errors.append(str(e))
                except Exception as e:
                    errors.append(str(e))
            if not found and variant=="base":
                missing.append({"id":i,"name":name,"variant":variant,
                    "reason":"No matching base image title found on individual page or standard file names","wikiPage":page})
        time.sleep(.12)
    # Merge with the previous manifest so a partial/rate-limited wiki response never drops working sprites.
    merged={}
    for item in previous + saved:
        if (ROOT / item.get("file","")).is_file():
            merged[(item.get("id"),item.get("variant"))]=item
    saved=list(merged.values())
    saved.sort(key=lambda x:(x.get("id",0),x.get("variant","")))
    base_ids={x["id"] for x in saved if x.get("variant")=="base"}
    missing=[{"id":i,"name":(row[0] if isinstance(row,list) else row.get("name")),
              "variant":"base","reason":"No matching base image title found in standard names, individual Loomian page, or sprite index pages",
              "wikiPage":"https://loomian-legacy.fandom.com/wiki/"+quote(str(row[0] if isinstance(row,list) else row.get("name","")).replace(" ","_"))}
             for i,row in enumerate(roster,1) if i not in base_ids]
    report={"sourceWiki":"https://loomian-legacy.fandom.com/","retrievalMethod":"Public MediaWiki Action API; standard file names, individual Loomian pages and sprite index pages; PNG/WebP/GIF payloads retained",
        "allowedVariants":["base","alpha","gamma","halloween"],"totalRosterEntries":total,
        "downloaded":len(saved),"missingBase":len(missing),
        "sprites":saved,"missingEntries":missing}
    MANIFEST.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT/"README.md").write_text("# Loomian Legacy sprites\n\nOnly Base, Alpha, Gamma and Halloween variants are collected where available. Original PNG/WebP/GIF formats are preserved. Every saved image records its individual Loomian wiki page, source file title and original image URL in manifest.json. Unavailable forms are not fabricated.\n\nLoomian Legacy artwork belongs to its respective owners, including Llama Train Studio. This is an unofficial fan simulator.\n",encoding="utf-8")
    print(f"Finished: {len(saved)} variant images; {len(missing)} base entries missing.",flush=True)

if __name__=="__main__": main()
