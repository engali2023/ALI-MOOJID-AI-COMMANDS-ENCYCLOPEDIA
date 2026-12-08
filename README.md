# ALI MOOJID AI COMMANDS ENCYCLOPEDIA

**فكرة المهندس علي موجد عباس**

A bilingual, provenance-preserving reference for AI product commands, terminal commands, community shortcuts, prompt vocabulary and reusable prompt templates.

## Project files

- [Main interface](./index.html)
- [Structured catalog](./data/entries.json)
- [Sources and methodology](./data/sources.json)
- [Taxonomy](./docs/TAXONOMY.md)
- [Quality policy and roadmap](./docs/QUALITY-AND-ROADMAP.md)
- [Python validator](./scripts/validate_catalog.py)

Repository: https://github.com/engali2023/ALI-MOOJID-AI-COMMANDS-ENCYCLOPEDIA

## Snapshot — 2026-12-08

| Measure | Count |
|---|---:|
| Total records | 2621 |
| Case-insensitive distinct command strings | 1810 |
| Vendor-documented records with direct vendor evidence | 698 |
| Unverified native-command claims | 125 |
| Community shortcut records | 1417 |
| Prompt vocabulary terms | 347 |
| Reusable copy-ready prompt templates | 24 |
| UI labels/actions | 3 |
| Alias records | 7 |

### Verified product slices

| Product / surface | Records |
|---|---:|
| Google Gemini CLI | 107 |
| GitHub Copilot app | 49 |
| OpenAI Codex TUI | 64 |
| OpenAI Codex CLI shell | 25 |
| Codex desktop composer claims (unverified) | 15 |

Counts describe records, not unique meanings or capabilities. Repeated strings may differ by product, surface, version, arguments, permissions or behavior.

## Classification rule

A slash-prefixed string is not automatically a built-in command. The catalog separates vendor-documented commands, unverified claims, community macros, custom shortcuts, aliases, UI actions, prompt vocabulary and reusable prompt templates. A prompt template is natural-language content, not an executable command.

## Data fields

Entries retain identifiers, command syntax, aliases, arguments, platform, surface, type, command class, Arabic/English descriptions, category, prerequisites, examples, source links, verification notes and version information where available.

## Contribution rules

1. Name the exact product and surface.
2. Prefer direct vendor documentation for native-command claims.
3. Record source URL and date/version checked.
4. Use the [taxonomy](./docs/TAXONOMY.md).
5. Never mark a community claim as official without vendor evidence.
6. Preserve meaningful duplicates when context differs.
7. Provide Arabic and English descriptions where practical.
8. Test runtime behavior before claiming it was observed.

## Scope and limitations

This is an expanding reference, not a claim that every AI command ever published has been collected. No universal registry covers every commercial product, private workspace, extension, plugin, regional rollout, local configuration and community macro.

Many legacy imported records still lack Arabic descriptions. The interface falls back to English for these records; a bilingual interface does not mean every record is fully translated.

Respect the licenses and attribution requirements of upstream sources. Imported materials do not necessarily share one license.
