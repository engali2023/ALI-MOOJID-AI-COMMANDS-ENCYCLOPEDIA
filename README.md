# ALI MOOJID AI COMMANDS ENCYCLOPEDIA

**فكرة المهندس علي موجد عباس**

A bilingual, provenance-preserving reference for AI product commands, terminal commands, community shortcuts, prompt vocabulary and reusable prompt templates.

## Live project

- Repository: https://github.com/engali2023/ALI-MOOJID-AI-COMMANDS-ENCYCLOPEDIA
- Main interface: [index.html](./index.html)
- Structured catalog: [data/entries.json](./data/entries.json)
- Sources and methodology: [data/sources.json](./data/sources.json)
- Taxonomy: [docs/TAXONOMY.md](./docs/TAXONOMY.md)
- Quality policy and roadmap: [docs/QUALITY-AND-ROADMAP.md](./docs/QUALITY-AND-ROADMAP.md)

## Catalog snapshot

Snapshot date: **2026-12-08**

| Measure | Count |
|---|---:|
| Records | 2,621 |
| Case-insensitive distinct strings | 1,810 |
| Vendor-documented records in the current catalog | 744 |
| Reusable prompt templates | 24 |
| Prompt vocabulary / instruction terms | 347 |
| Community shortcuts | 1,417 |
| Community entries that claim native behavior but are not independently verified | 64 |

Counts describe records, not necessarily unique meanings. A repeated token can refer to different products, surfaces, versions or behaviors.

| Unverified Codex desktop composer claims | 15 |
| Official Gemini CLI records | 107 |
| Official GitHub Copilot app records | 49 |
| Official Codex TUI records | 64 |
| Official Codex CLI subcommands | 25 |

## Important distinction

A slash-prefixed string is not automatically a built-in command. The catalog separates vendor-documented commands from community macros, custom shortcuts, aliases, UI actions, prompt words and copy-ready templates. A prompt template is not an executable slash command.

## Data format

Each record may include:
- `id`, `command`, `aliases`, `arguments`
- `platform`, `surface`, `type`, `command_class`
- `description_en`, `description_ar`, `detail_en`
- `category`, `requires`, `flags`, `example`, `examples`
- `source_name`, `source_url`, `official_docs`, `source_kind`
- `verification`, `version`

## How to contribute

1. Identify the exact product, interface/surface, version and command syntax.
2. Prefer vendor documentation for native-command claims.
3. Record the direct source URL and the date/version checked.
4. Classify the record using [the taxonomy](./docs/TAXONOMY.md).
5. Do not promote a community claim to official status without vendor evidence.
6. Preserve meaningful duplicates when context differs; use aliases only for true synonyms.
7. Include Arabic and English descriptions when possible.
8. Test the record in the named product before claiming observed runtime behavior.

## Scope and limitations

This is an expanding reference, not a claim that every AI command ever published has been collected. There is no universal authoritative registry covering every commercial product, private workspace, extension, plugin, local configuration and community macro. Product capabilities change frequently; check the linked vendor documentation and the actual command picker before use.

Imported source text is retained with provenance. Arabic descriptions are not yet complete across all legacy imported records; the interface falls back to the English source description where an Arabic description is missing.

## License and attribution

The catalog contains attributed references and editorially authored entries. Respect the licenses and attribution requirements of each upstream source. Do not assume that all imported source content shares one license.
