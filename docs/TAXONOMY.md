# Taxonomy and classification rules

**Project:** ALI MOOJID AI COMMANDS ENCYCLOPEDIA  
**Owner credit:** فكرة المهندس علي موجد عباس

The catalog separates two dimensions:
- `type`: editorial evidence/content category.
- `command_class`: operational form of the record.

A prefix such as `/`, `@`, `!`, or a command-looking phrase does not establish that a product natively supports it.

## Record types

| type | Meaning | Built-in? |
|---|---|---|
| `official` | Direct vendor documentation or vendor-maintained command implementation is attached | Yes, for the stated product/surface, subject to version and prerequisites |
| `official-claimed` | A source claims native behavior but direct vendor evidence is missing | Unverified; do not assume |
| `community` | Community-authored macro, shortcut, or convention | No, unless separately configured |
| `custom` | User/workspace-defined shortcut | Only after configuration |
| `prompt-term` | Individual word/operator that steers a model | Not a software command |
| `prompt-template` | Reusable multi-part natural-language prompt with placeholders | Not a native feature |
| `ui` | Menu label, UI action or control | Not necessarily text input |
| `alias` | Alternate spelling or synonym | Depends on its canonical target |

## Command classes

Use these values consistently:
- `slash-command`: input in a product's slash-command surface.
- `cli-command`: executable or terminal subcommand.
- `cli-flag`: command-line option or flag.
- `input-syntax`: special input syntax such as file inclusion or shell passthrough.
- `keyboard-shortcut`: key combination.
- `ui-action`: button, menu item or command-palette action.
- `community-shortcut`: community-defined shortcut.
- `custom-command`: user- or workspace-defined command.
- `prompt-term`: individual prompt word or operator.
- `prompt-template`: copy-ready prompt with variables.
- `alias`: alternate name for a canonical record.
- `unverified-claim`: native-command claim awaiting vendor confirmation.

## Evidence levels

1. **Vendor documented/implemented** — direct vendor documentation or vendor-maintained source.
2. **Vendor surface observed** — directly observed in the product UI/runtime, with version and surface recorded.
3. **Community documented** — described by a community repository or guide.
4. **Unverified claim** — called official/native by a secondary source without a verifiable vendor reference.
5. **Editorial template** — original reusable instruction, not a product capability.

The current `verification` field stores a human-readable evidence note. Future schema revisions should normalize this into `verification_level`, `checked_at`, `product_version`, `platform_url`, and `availability_notes`.

## Official classification gate

An `official` record must have:
- exact product and surface;
- canonical syntax and arguments;
- at least one direct vendor URL in `official_docs`;
- a source/version note and known prerequisites;
- no contradiction with the current vendor reference.

If direct evidence is missing, use `official-claimed` or `community`, not `official`. A vendor command may be hidden behind a plan, feature flag, OS, region or rollout; state this where known.

## Duplicate policy

Do not remove repeated strings solely because their text matches. Preserve distinct records when product, surface, arguments, prerequisites, version or behavior differ. Exact case-insensitive counts are lexical counts, not semantic deduplication.

## Minimum fields

`id`, `command`, `platform`, `surface`, `type`, `command_class`, `description_en`, `source_name`, `source_url`, `source_kind`, `verification`, and `version`.

Vendor-native commands also require a direct `official_docs` URL. Community entries must cite the originating page and explain whether configuration is required. Prompt templates must identify placeholders and remain explicitly non-native.
