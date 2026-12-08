# Data dictionary

Each object in `data/entries.json` represents one catalog record. Records are not assumed to be globally unique by command text: platform, surface, version, provenance and behavior matter.

| Field | Purpose |
|---|---|
| `id` | Stable unique record identifier |
| `command` | Exact command, shortcut, token, UI label or template title |
| `aliases` | Alternate spellings or names |
| `arguments` | Argument syntax or placeholders |
| `platform` | Product/platform family |
| `surface` | Exact app, CLI, IDE, web or other interaction surface |
| `type` | Evidence/content type; see taxonomy |
| `command_class` | Operational form; see taxonomy |
| `description_en` | English explanation |
| `description_ar` | Arabic explanation |
| `detail_en` | Additional technical detail |
| `category` | Functional category in English |
| `category_ar` | Functional category in Arabic, when available |
| `requires` | Required plan, context, configuration, permissions or setup |
| `flags` | Related CLI flags/options |
| `example` / `examples` | Usage examples; omit rather than invent |
| `source_name` | Human-readable originating source |
| `source_url` | URL of the originating source |
| `source_kind` | Source class, e.g. vendor documentation or community repository |
| `official_docs` | Direct vendor references supporting native behavior |
| `verification` | Human-readable evidence note |
| `verification_level` | Normalized evidence level |
| `checked_at` | Date the vendor reference was checked |
| `version` | Product/version or catalog snapshot reference |
| `availability_notes` | Known plan, OS, region, rollout, permission or session limitations |
| `language` | Language metadata where supplied |

## Metadata

The top-level `meta.counts` object is computed from the entries array. `meta.sources` and `data/sources.json:sources` must contain exactly the current source names and their record counts. Run `python scripts/validate_catalog.py` after modifying the catalog.

## Safe editing rules

- Never reuse an existing ID.
- Never change a record's source attribution to make it appear official.
- Do not infer command support from a slash prefix.
- Do not add examples or prerequisites unless supported by the source or a recorded test.
- Preserve separate records when context changes the behavior.
- Keep Arabic and English descriptions aligned in meaning.
