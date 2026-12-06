#!/usr/bin/env python3
"""Generate format: 1 index.json for this static Omarchy Mobile widget store."""

import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent


def parse_owl(text: str) -> dict:
    name_m = re.search(r'widget\s+"([^"]+)"', text)
    size_m = re.search(r'size\s*:\s*(\d+)x(\d+)', text)
    desc_m = re.search(r'description\s*:\s*"([^"]*)"', text)
    ver_m = re.search(r'version\s*:\s*"([^"]*)"', text)
    lic_m = re.search(r'license\s*:\s*"([^"]*)"', text)
    cat_m = re.search(r'category\s*:\s*"([^"]*)"', text)
    return {
        "title": (name_m.group(1) if name_m else "widget").replace("-", " ").title(),
        "description": desc_m.group(1) if desc_m else "",
        "version": ver_m.group(1) if ver_m else "1.0",
        "license": lic_m.group(1) if lic_m else "MIT",
        "category": cat_m.group(1) if cat_m else "utility",
        "size": [int(size_m.group(1)), int(size_m.group(2))] if size_m else [2, 2],
    }


def main() -> int:
    widgets = []
    for owl_path in sorted((ROOT / "widgets").glob("*/*/widget.owl")):
        rel_owl = owl_path.relative_to(ROOT).as_posix()
        author = owl_path.parent.parent.name
        name = owl_path.parent.name
        raw = owl_path.read_bytes()
        meta = parse_owl(raw.decode("utf-8"))
        preview_path = owl_path.parent / "preview.png"
        entry = {
            "id": f"{author}/{name}",
            "name": meta["title"],
            "author": author,
            "description": meta["description"],
            "version": meta["version"],
            "category": meta["category"],
            "license": meta["license"],
            "size": meta["size"],
            "path": rel_owl,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "owl": 1,
            "commands": [],
            "requires": {},
        }
        if preview_path.is_file():
            entry["preview"] = preview_path.relative_to(ROOT).as_posix()
            entry["previewSha256"] = hashlib.sha256(preview_path.read_bytes()).hexdigest()
        widgets.append(entry)

    index = {
        "format": 1,
        "name": "Omarchy Mobile POC Store",
        "widgets": widgets,
    }
    (ROOT / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Wrote index.json with {len(widgets)} widgets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
