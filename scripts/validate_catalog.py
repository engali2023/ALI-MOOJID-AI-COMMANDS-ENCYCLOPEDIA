#!/usr/bin/env python3
"""Validate the encyclopedia JSON, IDs, source counts and evidence policy."""
from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
def read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: {path}: {exc}")
        sys.exit(2)

db = read_json(ROOT / "data" / "entries.json")
src = read_json(ROOT / "data" / "sources.json")
entries = db.get("entries", [])
allowed = {"official","official-claimed","community","prompt-term","prompt-template","ui","alias","custom"}
errors, warnings = [], []
ids = [e.get("id") for e in entries]
dupes = [k for k,v in Counter(ids).items() if not k or v > 1]
if dupes: errors.append(f"missing/duplicate IDs: {dupes[:20]}")
for i,e in enumerate(entries):
    for field in ("id","command","platform","surface","type","source_name","source_url"):
        if not e.get(field): errors.append(f"entry {i}: missing {field}")
    if e.get("type") not in allowed: errors.append(f"entry {i}: invalid type {e.get('type')}")
    if e.get("type") == "official" and not e.get("official_docs"):
        errors.append(f"entry {i}: official without official_docs ({e.get('id')})")
    for field in ("source_url",):
        if e.get(field) and urlparse(e[field]).scheme not in {"http","https"}:
            errors.append(f"entry {i}: invalid {field}")
    if not e.get("description_ar"): warnings.append(f"Arabic description missing: {e.get('id')}")
    if not e.get("description_en"): warnings.append(f"English description missing: {e.get('id')}")
actual = Counter(e.get("source_name") for e in entries)
for s in src.get("sources",[]):
    if s.get("count") != actual.get(s.get("name"),0):
        errors.append(f"source count mismatch: {s.get('name')}")
meta = db.get("meta",{}).get("counts",{})
unique = len({str(e.get("command","")).casefold() for e in entries})
if meta.get("raw_imported") != len(entries): errors.append("raw_imported mismatch")
if meta.get("unique_command_tokens") != unique: errors.append("unique_command_tokens mismatch")
if meta.get("official_vendor_entries") != sum(e.get("type")=="official" for e in entries):
    errors.append("official_vendor_entries mismatch")
print(f"Records: {len(entries)} | Unique strings: {unique}")
print("Types:", dict(Counter(e.get("type") for e in entries)))
print(f"Arabic descriptions missing: {sum(not e.get('description_ar') for e in entries)}")
print(f"Warnings: {len(warnings)} | Errors: {len(errors)}")
for msg in errors: print("ERROR:",msg)
sys.exit(1 if errors else 0)
