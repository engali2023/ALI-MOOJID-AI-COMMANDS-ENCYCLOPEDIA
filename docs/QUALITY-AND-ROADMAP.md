# Quality policy and expansion roadmap

## Current snapshot

As of 2026-12-08, the structured catalog contains 2,621 records from the four established reference sources plus curated vendor-documented commands and original prompt templates.

The catalog includes:
- 744 records typed as vendor-documented in this snapshot.
- 1,417 community shortcut records.
- 347 prompt vocabulary records.
- 24 reusable prompt templates.
- 64 community records that claim native behavior but remain unverified.
- 3 UI records and 7 aliases.

These are record counts. They are not counts of unique capabilities, and the official count does not mean every entry is available in every account or version.

## Quality gaps to resolve

1. **Arabic coverage:** many legacy imported records do not yet have Arabic descriptions. The interface falls back to English; this must not be mistaken for completed translation.
2. **Verification granularity:** some imported Atlas records have vendor links, while some entries lack direct links. Review every official record and downgrade unsupported claims.
3. **Version freshness:** store the exact product version and date checked for every command. Recheck commands against the live vendor reference.
4. **Command class normalization:** backfill `command_class` for every record, distinguishing slash commands, CLI commands, flags, keyboard shortcuts, UI actions, input syntax and prompt templates.
5. **Prompt template quality:** expand templates by professional domain and provide variables, expected output shape, and validation criteria.
6. **Keyboard shortcut coverage:** add product-specific keyboard shortcuts only from official documentation, including OS/platform differences.
7. **Coverage expansion:** systematically research official documentation for Claude Code, Gemini CLI, GitHub Copilot, OpenAI Codex, Cursor, Windsurf, VS Code AI features, Microsoft Copilot, image/video generation platforms and major AI applications.
8. **Automated validation:** check schema validity, unique IDs, source URLs, empty descriptions, invalid types, duplicate IDs, and broken internal links on every update.

## Suggested release gates

A record is publishable only if:
- its product and exact surface are named;
- its syntax and arguments are recorded faithfully;
- its type and command class are correct;
- its source and evidence level are explicit;
- it is not presented as official without vendor evidence;
- the Arabic and English description fields are completed where practical.

## Data integrity checks

Before release, run:
- JSON parse validation;
- unique `id` validation;
- type and command_class allowlist validation;
- URL shape validation;
- count reconciliation between entries.json and sources.json;
- sample manual checks from each source;
- responsive interface and search/filter tests.

## Known limitations

This is an extensive but incomplete global catalog. It cannot guarantee every private, account-gated, regional, experimental or newly released command. Some source repositories may contain outdated or speculative entries. The source of truth for native behavior is the current vendor documentation and the actual product surface.
