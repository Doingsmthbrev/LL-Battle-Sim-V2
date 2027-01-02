# Retry marker: import workflow is safe to rerun; existing sprite entries are preserved.\n#!/usr/bin/env python3
"""Import screenshot-derived Loomian sprites without replacing original wiki assets."""
from pathlib import Path
import json, re, shutil, zipfile

ROOT = Path(__file__).resolve().parents[1]
SPRITES = ROOT / "sprites"
ARCHIVES = [ROOT / "loomian_sprites_090-265.zip", ROOT / "loomian_sprites_266-398_enhanced.zip"]
TYPE_ARCHIVE = ROOT / "ll_type_sprites.zip"
manifest_path = SPRITES / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {"sprites": []}
entries = manifest.setdefault("sprites", [])
known = {(int(x.get("id", 0)), str(x.get("variant", "")).lower()) for x in entries}
added = 0
skipped = []
pattern = re.compile(r"^(\d{3})-(.+?)-(base|alpha|gamma)\.png$", re.I)

for archive in ARCHIVES:
    if not archive.exists():
        print(f"Archive not present (skipping): {archive.name}")
        continue
    with zipfile.ZipFile(archive) as zf:
        for member in zf.infolist():
            if member.is_dir() or not member.filename.lower().endswith(".png"):
                continue
            match = pattern.match(Path(member.filename).name)
            if not match:
                continue
            loomian_id, slug, variant = int(match.group(1)), match.group(2), match.group(3).lower()
            if (loomian_id, variant) in known:
                skipped.append(f"{loomian_id:03d}/{variant}: existing manifest entry")
                continue
            target_name = f"{loomian_id:03d}-{slug}-{variant}.png"
            target = SPRITES / target_name
            if target.exists():
                skipped.append(f"{loomian_id:03d}/{variant}: file already exists")
                continue
            target.write_bytes(zf.read(member))
            name = slug.replace("-", " ").title()
            entries.append({
                "id": loomian_id, "name": name, "variant": variant,
                "file": f"sprites/{target_name}",
                "source": "user-supplied screenshot catalogue",
                "enhancement": "2x nearest-neighbour enlargement; restrained unsharp mask" if "266-398" in archive.name else "screenshot crop"
            })
            known.add((loomian_id, variant))
            added += 1

entries.sort(key=lambda x: (int(x.get("id", 0)), str(x.get("variant", ""))))
manifest["downloaded"] = len(entries)
manifest["screenshotImported"] = sum(1 for x in entries if x.get("source") == "user-supplied screenshot catalogue")
manifest["importNotes"] = "Screenshot-derived Base, Alpha and Gamma crops are distinguished from original wiki assets by the source field."
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Imported {added} PNG sprites; retained {len(entries)-added} existing manifest entries.")
print(f"Screenshot-derived total: {manifest['screenshotImported']}.")
if TYPE_ARCHIVE.exists():
    with zipfile.ZipFile(TYPE_ARCHIVE) as zf:
        for member in zf.infolist():
            if member.is_dir():
                continue
            name = Path(member.filename)
            if not name.parts or name.parts[0] != "types" or ".." in name.parts:
                continue
            target = ROOT / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(zf.read(member))
    print("Imported type sprite archive.")
if skipped:
    print("Skipped:", *skipped[:30], sep="\n- ")
