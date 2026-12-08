# Taxonomy and classification rules

**Project:** ALI MOOJID AI COMMANDS ENCYCLOPEDIA  
**Owner credit:** فكرة المهندس علي موجد عباس

## 1. Two independent dimensions

The catalog uses two separate fields:

- `type`: the editorial/evidence category of the record.
- `command_class`: the operational form or interaction shape.

A prefix such as `/`, `@`, `!`, `#`, or a command-looking phrase does not prove that a product natively supports it.

## 2. Record types

| type | Meaning | Native product feature? |
|---|---|---|
| `official` | Direct vendor documentation or vendor-maintained implementation is attached for the stated surface | Yes, scoped to that surface and prerequisites |
| `official-claimed` | A source claims native behavior but direct vendor evidence is missing | Unverified |
| `community` | Community-authored macro, shortcut, alias or convention | No, unless configured |
| `custom` | User/workspace-defined shortcut | Only after configuration |
| `prompt-term` | Individual word/operator that steers a model | Not a software command |
| `prompt-template` | Reusable multi-part natural-language prompt with placeholders | Not a native feature |
| `ui` | Menu label, UI action or control | Not necessarily text input |
| `alias` | Alternate spelling or synonym | Depends on canonical target |

## 3. Command classes

Use these values consistently:

- `slash-command`: input in a product's slash-command surface.
- `cli-command`: executable or terminal subcommand.
- `cli-flag`: command-line option or flag.
- `input-syntax`: special input syntax such as file inclusion, context mention or shell passthrough.
- `keyboard-shortcut`: key combination.
- `ui-action`: button, menu item or command-palette action.
- `community-shortcut`: community-defined shortcut or macro.
- `custom-command`: user- or workspace-defined command.
- `prompt-term`: individual prompt word or operator.
- `prompt-template`: copy-ready prompt with variables.
- `alias`: alternate name for a canonical record.
- `unverified-claim`: native-command claim awaiting vendor confirmation.

## 4. Evidence levels

| verification_level | Meaning | Use |
|---|---|---|
| `vendor-documented` | Direct vendor documentation or vendor-maintained implementation | Official records |
| `vendor-observed` | Directly observed in product UI/runtime with version and surface recorded | Official records only when observation details are retained |
| `community-documented` | Described by a community repository or guide | Community records |
| `unverified-claim` | Secondary source claims native behavior without direct vendor evidence | Official-claimed records |
| `editorial-vocabulary` | Prompt vocabulary curated from a dictionary or source | Prompt terms |
| `editorial-template` | Original reusable natural-language instruction | Prompt templates |
| `ui-reference` | Interface label/action reference | UI records |
| `alias-reference` | Alternate name or spelling | Alias records |

## 5. Official classification gate

An `official` record must have:
1. Exact product and surface.
2. Canonical syntax and arguments.
3. At least one direct vendor URL in `official_docs`.
4. A source/version note and `checked_at` date.
5. A compatible `verification_level`.
6. No known contradiction with the current vendor reference.

If direct evidence is missing, use `official-claimed` or `community`, not `official`. Availability may depend on plan, feature flag, OS, region, permissions, rollout, extensions or session context; record those constraints when known.

## 6. Duplicate policy

Do not remove repeated strings solely because their text matches. Preserve distinct records when product, surface, arguments, prerequisites, version, provenance or behavior differs. Exact case-insensitive counts are lexical counts, not semantic deduplication.

Aliases should point to or name a canonical target when that relationship is known. Do not merge a community shortcut into an official record merely because the syntax matches.

## 7. Minimum fields

All records require `id`, `command`, `platform`, `surface`, `type`, `command_class`, `description_en`, `description_ar`, `source_name`, `source_url`, `source_kind`, `verification` and `version`.

Vendor-native commands also require `official_docs`, `verification_level` and `checked_at`. Community entries must cite the originating page and explain whether configuration is required. Prompt templates must identify placeholders and remain explicitly non-native.
