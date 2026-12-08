# ALI MOOJID AI COMMANDS ENCYCLOPEDIA

**فكرة المهندس علي موجد عباس**

A bilingual, provenance-preserving encyclopedia of AI product commands, CLI commands and flags, input syntax, keyboard shortcuts, UI actions, community macros, prompt vocabulary and reusable prompt templates.

> **Important:** A slash-prefixed string is not automatically a built-in command. Every entry must be read in the context of its named product, surface, evidence level, version and prerequisites.

## Live encyclopedia

- **Main interface:** [Open the encyclopedia](./index.html)
- **Structured catalog:** [data/entries.json](./data/entries.json)
- **Source registry and computed statistics:** [data/sources.json](./data/sources.json)
- **Taxonomy:** [docs/TAXONOMY.md](./docs/TAXONOMY.md)
- **Data dictionary:** [docs/DATA-DICTIONARY.md](./docs/DATA-DICTIONARY.md)
- **Platform coverage:** [docs/PLATFORM-COVERAGE.md](./docs/PLATFORM-COVERAGE.md)
- **Quality policy and roadmap:** [docs/QUALITY-AND-ROADMAP.md](./docs/QUALITY-AND-ROADMAP.md)
- **Contribution guide:** [docs/CONTRIBUTING.md](./docs/CONTRIBUTING.md)
- **Release checklist:** [docs/RELEASE-CHECKLIST.md](./docs/RELEASE-CHECKLIST.md)
- **Python validator:** [scripts/validate_catalog.py](./scripts/validate_catalog.py)

Repository: https://github.com/engali2023/ALI-MOOJID-AI-COMMANDS-ENCYCLOPEDIA

## Catalog snapshot — 2026-12-08

| Measure | Records |
|---|---:|
| Total catalog records | 2,913 |
| Case-insensitive distinct command strings | 1,972 |
| Repeated string occurrences beyond first | 941 |
| Vendor-documented entries | 987 |
| Unverified native-command claims | 125 |
| Community shortcuts and macros | 1,418 |
| Prompt vocabulary terms | 347 |
| Reusable prompt templates | 24 |
| UI labels/actions | 3 |
| Aliases | 9 |
| Entries with Arabic descriptions | 2,913 / 2,913 |
| Entries with English descriptions | 2,913 / 2,913 |

The original four reference collections contributed 2,385 records before additional vendor documentation and curated records were added: GPT Slash Prompts (988), Custom AI Slash Prompts (763), Slash Command Atlas (547), and Prompt Almanac vocabulary (87). This is an import baseline, not a count of unique capabilities.

## Platform coverage

| Platform / product grouping | Records |
|---|---:|
| ChatGPT / OpenAI (as categorized by source) | 988 |
| ChatGPT / Claude / Universal (requires definition or skill) | 763 |
| Claude Code | 262 |
| OpenAI Codex | 232 |
| GitHub Copilot | 190 |
| GitHub Copilot CLI | 164 |
| Google Gemini CLI | 107 |
| Universal prompt language | 87 |
| Visual Studio Code | 85 |
| Universal / Cross-platform | 24 |
| Visual Studio Code / GitHub Copilot | 11 |

Counts are records, not unique features. A matching string may have different behavior across products or surfaces.

## Classification

The catalog separates:
- **Official:** direct vendor evidence for the exact product surface.
- **Official-claimed:** a source describes a native command, but direct vendor evidence is not attached.
- **Community:** user-created macros, aliases or prompt conventions.
- **Custom:** configured user/workspace shortcuts.
- **Prompt term:** an individual instruction word or operator.
- **Prompt template:** a reusable natural-language instruction with placeholders.
- **UI:** a menu label or interface action.
- **Alias:** an alternate spelling or name linked to another entry.

Operational form is a separate field: slash command, CLI command, CLI flag, input syntax, keyboard shortcut, UI action, community shortcut, custom command, prompt term, prompt template or alias.

## Data quality and reproducibility

Run the validator from the repository root:

```bash
python scripts/validate_catalog.py
```

The validator checks JSON parsing, unique IDs, required fields, URL validity, official evidence requirements, Arabic/English descriptions, source registry counts and computed metadata. Statistics are derived from the entries array rather than manually maintained.

## Source and attribution policy

Every record retains its source name and source URL. Direct vendor references are stored separately in `official_docs`. Community-derived records remain attributed to their originating collections. Respect each upstream repository's license and attribution terms; inclusion does not imply that all sources share one license.

## Scope and limitations

This is a versioned reference, not a claim that every command ever published has been collected. Product commands can change with version, plan, operating system, region, permissions, rollout and active extensions. Check the source and the product's live command picker before relying on a command.
