#!/usr/bin/env python3
"""Validate the bilingual AI command encyclopedia and its provenance metadata."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_TYPES = {
    "official", "official-claimed", "community", "custom",
    "prompt-term", "prompt-template", "ui", "alias",
}
ALLOWED_CLASSES = {
    "slash-command", "cli-command", "cli-flag", "input-syntax",
    "keyboard-shortcut", "ui-action", "community-shortcut",
    "custom-command", "prompt-term", "prompt-template", "alias",
    "unverified-claim",
}
REQUIRED = (
    "id", "command", "platform", "surface", "type", "command_class",
    "description_en", "description_ar", "source_name", "source_url",
    "source_kind", "verification", "version",
)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: {path.relative_to(ROOT)}: {exc}")
        raise SystemExit(2)


def valid_url(value: str) -> bool:
    try:
        parsed = urlparse(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.netloc)
    except Exception:
        return False


def main() -> int:
    db = load_json(ROOT / "data" / "entries.json")
    registry = load_json(ROOT / "data" / "sources.json")
    entries = db.get("entries", [])
    errors: list[str] = []
    warnings: list[str] = []

    ids = [entry.get("id") for entry in entries]
    duplicate_ids = [key for key, count in Counter(ids).items() if not key or count > 1]
    if duplicate_ids:
        errors.append(f"missing/duplicate IDs: {duplicate_ids[:20]}")

    for index, entry in enumerate(entries):
        label = entry.get("id") or f"entry[{index}]"
        for field in REQUIRED:
            if not entry.get(field):
                errors.append(f"{label}: missing required field '{field}'")
        if entry.get("type") not in ALLOWED_TYPES:
            errors.append(f"{label}: invalid type '{entry.get('type')}'")
        if entry.get("command_class") not in ALLOWED_CLASSES:
            errors.append(f"{label}: invalid command_class '{entry.get('command_class')}'")
        if entry.get("source_url") and not valid_url(entry["source_url"]):
            errors.append(f"{label}: invalid source_url")
        for url in entry.get("official_docs") or []:
            if not valid_url(url):
                errors.append(f"{label}: invalid official_docs URL '{url}'")

        if entry.get("type") == "official":
            if not entry.get("official_docs"):
                errors.append(f"{label}: official record has no direct vendor reference")
            if entry.get("verification_level") != "vendor-documented":
                errors.append(f"{label}: official record must use vendor-documented evidence")
            if not entry.get("checked_at"):
                errors.append(f"{label}: official record has no checked_at date")
        if entry.get("type") == "official-claimed":
            if entry.get("verification_level") != "unverified-claim":
                errors.append(f"{label}: official-claimed record must be marked unverified-claim")
        if not entry.get("description_ar"):
            errors.append(f"{label}: missing Arabic description")
        if not entry.get("description_en"):
            errors.append(f"{label}: missing English description")
        if not entry.get("example") and not entry.get("examples"):
            warnings.append(f"{label}: no example recorded")

    source_counts = Counter(entry.get("source_name") for entry in entries)
    actual_sources = {name: count for name, count in source_counts.items() if name}
    for label, source_list in (
        ("entries.json meta.sources", db.get("meta", {}).get("sources", [])),
        ("sources.json sources", registry.get("sources", [])),
    ):
        listed = {item.get("name"): item.get("count") for item in source_list}
        if listed != actual_sources:
            errors.append(f"{label} does not exactly match source counts in entries.json")

    counts = db.get("meta", {}).get("counts", {})
    expected = {
        "total_records": len(entries),
        "raw_imported": len(entries),
        "unique_command_tokens": len({str(e.get("command", "")).casefold() for e in entries}),
        "repeated_token_occurrences": len(entries) - len({str(e.get("command", "")).casefold() for e in entries}),
        "official_vendor_entries": sum(e.get("type") == "official" for e in entries),
        "official_claims_unverified": sum(e.get("type") == "official-claimed" for e in entries),
        "community_entries": sum(e.get("type") == "community" for e in entries),
        "prompt_term_entries": sum(e.get("type") == "prompt-term" for e in entries),
        "prompt_template_entries": sum(e.get("type") == "prompt-template" for e in entries),
        "entries_with_arabic": sum(bool(e.get("description_ar", "").strip()) for e in entries),
        "entries_with_english": sum(bool(e.get("description_en", "").strip()) for e in entries),
    }
    for key, value in expected.items():
        if counts.get(key) != value:
            errors.append(f"meta.counts.{key}: expected {value}, found {counts.get(key)}")
        if registry.get("counts", {}).get(key) != value:
            errors.append(f"sources.json counts.{key}: expected {value}, found {registry.get('counts', {}).get(key)}")

    for key, value in counts.get("taxonomy_class_counts", {}).items():
        actual = sum(entry.get("command_class") == key for entry in entries)
        if value != actual:
            errors.append(f"taxonomy_class_counts.{key}: expected {actual}, found {value}")

    print(f"Records: {len(entries):,}")
    print(f"Distinct command strings (case-insensitive): {len({str(e.get('command', '')).casefold() for e in entries}):,}")
    print(f"Types: {dict(Counter(e.get('type') for e in entries))}")
    print(f"Arabic descriptions: {expected['entries_with_arabic']:,}/{len(entries):,}")
    print(f"Warnings: {len(warnings):,} | Errors: {len(errors):,}")
    for warning in warnings[:30]:
        print("WARNING:", warning)
    if len(warnings) > 30:
        print(f"... {len(warnings) - 30} additional warnings")
    for error in errors:
        print("ERROR:", error)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
