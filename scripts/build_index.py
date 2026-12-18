#!/usr/bin/env python3
"""Rebuild index.json and index.md from the plugin files."""
import json
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
entries = []
for path in sorted((ROOT / "plugins").glob("*/*.yaml")):
    data = yaml.safe_load(path.read_text())
    data["_file"] = str(path.relative_to(ROOT))
    entries.append(data)

index = {"count": len(entries), "languages": {}, "categories": {}, "plugins": []}
by_lang = defaultdict(lambda: {"count": 0, "categories": {}})
for e in entries:
    lang = e["language"]
    cat = e["category"]
    by_lang[lang]["count"] += 1
    by_lang[lang]["categories"][cat] = by_lang[lang]["categories"].get(cat, 0) + 1
    c = index["categories"].setdefault(cat, {"count": 0, "keys": []})
    c["count"] += 1
    c["keys"].append(e["key"])
    index["plugins"].append({
        "key": e["key"],
        "language": lang,
        "category": cat,
        "severity": e["severity"],
        "title": e["title"],
        "file": e["_file"],
    })
index["languages"] = {k: dict(v) for k, v in sorted(by_lang.items())}

(ROOT / "index.json").write_text(json.dumps(index, indent=2) + "\n")

lines = [
    "# Corpus index",
    "",
    f"{len(entries)} plugins across {len(index['languages'])} language(s) and {len(index['categories'])} categories.",
    "",
]
for lang, meta in sorted(index["languages"].items()):
    lines += [f"## {lang} ({meta['count']})", ""]
    for cat, n in sorted(meta["categories"].items()):
        lines.append(f"- `{cat}` — {n}")
    lines.append("")
lines += ["## All plugins", "", "| key | severity | title |", "| --- | --- | --- |"]
for p in index["plugins"]:
    title = p["title"].replace("|", "\\|")
    lines.append(f"| `{p['key']}` | {p['severity']} | [{title}]({p['file']}) |")
lines.append("")
(ROOT / "index.md").write_text("\n".join(lines))
print(f"indexed {len(entries)} plugins")
