#!/usr/bin/env python3
"""Validate the corpus without third-party dependencies.

Checks: schema-required fields, key/filename agreement, key uniqueness,
language/directory agreement, evidence shape and URL shape, index freshness.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "key", "language", "category", "title", "severity", "what_to_look_for",
    "signals", "why_it_matters", "how_they_fixed_it", "evidence", "tags", "applies_to",
]
SEVERITIES = {"critical", "high", "medium", "low"}
KEY_RE = re.compile(r"^[a-z0-9_]+(\.[a-z0-9_]+){2}$")
URL_RE = re.compile(r"^https://github\.com/[^/]+/[^/]+/pull/[0-9]+$")
PROJECT_RE = re.compile(r"^[^/]+/[^/]+$")

errors = []
entries = {}
files = sorted((ROOT / "plugins").glob("*/*.yaml"))

if not files:
    errors.append("no plugin files found")

for path in files:
    lang_dir = path.parent.name
    try:
        data = yaml.safe_load(path.read_text())
    except yaml.YAMLError as exc:
        errors.append(f"{path.relative_to(ROOT)}: bad YAML: {exc}")
        continue
    if not isinstance(data, dict):
        errors.append(f"{path.relative_to(ROOT)}: top level must be a mapping")
        continue
    for field in REQUIRED:
        if field not in data or data[field] in (None, "", []):
            errors.append(f"{path.relative_to(ROOT)}: missing/empty {field}")
    key = data.get("key", "")
    if key:
        if not KEY_RE.match(key):
            errors.append(f"{path.relative_to(ROOT)}: invalid key shape '{key}'")
        if path.stem != key:
            errors.append(f"{path.relative_to(ROOT)}: filename must be '{key}.yaml'")
        if key in entries:
            errors.append(f"{path.relative_to(ROOT)}: duplicate key '{key}'")
        entries[key] = data
    if data.get("language") != lang_dir:
        errors.append(f"{path.relative_to(ROOT)}: language '{data.get('language')}' != directory '{lang_dir}'")
    if data.get("severity") not in SEVERITIES:
        errors.append(f"{path.relative_to(ROOT)}: bad severity '{data.get('severity')}'")
    for field in ("what_to_look_for", "signals", "tags", "applies_to"):
        val = data.get(field)
        if val is not None and not isinstance(val, list):
            errors.append(f"{path.relative_to(ROOT)}: {field} must be a list")
    for i, ev in enumerate(data.get("evidence") or []):
        if not isinstance(ev, dict):
            errors.append(f"{path.relative_to(ROOT)}: evidence[{i}] must be a mapping")
            continue
        for field in ("project", "pr", "url", "path", "reviewer_comment", "outcome"):
            if field not in ev:
                errors.append(f"{path.relative_to(ROOT)}: evidence[{i}] missing {field}")
        if "url" in ev and not URL_RE.match(str(ev["url"])):
            errors.append(f"{path.relative_to(ROOT)}: evidence[{i}] bad url")
        if "project" in ev and not PROJECT_RE.match(str(ev["project"])):
            errors.append(f"{path.relative_to(ROOT)}: evidence[{i}] bad project")
        if "pr" in ev and not isinstance(ev["pr"], int):
            errors.append(f"{path.relative_to(ROOT)}: evidence[{i}] pr must be an integer")

index_path = ROOT / "index.json"
if index_path.exists():
    index = json.loads(index_path.read_text())
    indexed = {p["key"] for p in index.get("plugins", [])}
    if indexed != set(entries):
        missing = sorted(set(entries) - indexed)
        stale = sorted(indexed - set(entries))
        if missing:
            errors.append(f"index.json missing keys: {missing[:5]}")
        if stale:
            errors.append(f"index.json has stale keys: {stale[:5]}")
    if index.get("count") != len(entries):
        errors.append(f"index.json count {index.get('count')} != {len(entries)}")
else:
    errors.append("index.json missing (run scripts/build_index.py)")

by_language = {}
for key in entries:
    lang = key.split(".")[0]
    by_language[lang] = by_language.get(lang, 0) + 1

print(f"validated {len(files)} plugin files")
for lang, n in sorted(by_language.items()):
    print(f"  {lang}: {n}")
if errors:
    for err in errors:
        print(f"ERROR {err}", file=sys.stderr)
    sys.exit(1)
print("OK")
