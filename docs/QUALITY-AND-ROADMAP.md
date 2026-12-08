# Quality policy and expansion roadmap

## Snapshot — 2026-12-08

- Total records: 2913
- Case-insensitive distinct command strings: 1972
- Repeated string occurrences beyond the first: 941
- Vendor-documented records: 987
- Unverified native-command claims: 125
- Community shortcuts: 1418
- Prompt vocabulary terms: 347
- Reusable prompt templates: 24
- Arabic descriptions: 2913/2913
- English descriptions: 2913/2913

All totals are computed from `data/entries.json`. The validator checks the source registries and metadata against the records.

## Verification policy

A record is `official` only when a direct vendor documentation URL or vendor-maintained implementation is attached for the exact product surface. Community descriptions alone do not establish native status. Claims without direct vendor evidence remain `official-claimed` or `community`.

Availability depends on product, surface, version, account, region, permissions, rollout and installed extensions. The evidence date is not a guarantee that a command remains available indefinitely.

## Current quality baseline

- IDs are unique.
- Every record has Arabic and English descriptions.
- Every official record has at least one direct vendor reference.
- Source counts and metadata are generated from the actual catalog.
- Lexical duplicates are preserved when provenance or execution context differs.

Remaining enrichment gaps:
1. Some imported legacy records do not yet have examples.
2. Some imported records do not yet have an Arabic category label.
3. Availability notes are incomplete for a portion of the imported catalog.
4. Community and editorial entries should be progressively enriched with canonical aliases, placeholders and configuration steps where the source supports them.
5. Official command lists need periodic revalidation against live vendor documentation and product command pickers.

## Expansion roadmap

### Phase A — Data integrity
- Keep the Python validator passing before each release.
- Check all source registry counts against `entries.json`.
- Add duplicate-ID, evidence-level, URL and language checks.
- Record meaningful changes in the changelog.

### Phase B — Official platform coverage
- Recheck Claude Code, Cursor, Windsurf, Gemini CLI, GitHub Copilot CLI/app, VS Code and OpenAI Codex.
- Add Microsoft 365 Copilot and Gemini CLI changes only from direct vendor references.
- Separate app, web, desktop, IDE and terminal surfaces.
- Record platform-specific aliases, prerequisites and feature gates.

### Phase C — Community command library
- Preserve original attribution and source links.
- Mark required custom instructions, skills, extensions or routers.
- Separate macros from actual product commands.
- Add examples only when supported by source material or tested behavior.

### Phase D — Prompt engineering encyclopedia
- Expand image, video, audio, writing, coding, analysis and research vocabulary.
- Add prompt templates with explicit variables, output schemas and evaluation criteria.
- Keep vocabulary terms separate from full prompt templates and product commands.

### Phase E — Interface and release quality
- Add filters for command class and evidence level.
- Add safe copy/export functions and keyboard accessibility.
- Test Arabic/English switching, responsive layouts, filtering and source links.
- Validate all generated statistics from the live JSON data.

## Release gates

- Exact product and surface are named.
- Syntax and arguments are accurate.
- Type, command class and evidence level are correct.
- Source and evidence are explicit.
- No unsupported official claim is presented as verified.
- Arabic and English descriptions are present.
- JSON, IDs, source counts and computed metadata pass validation.
- The interface loads the complete catalog without console errors.

## Scope

No public source can guarantee a complete worldwide inventory of commands. Private workspaces, regional rollouts, experimental features, plugins and custom shortcuts make absolute completeness impossible. Maintain this as a versioned, sourced encyclopedia.
