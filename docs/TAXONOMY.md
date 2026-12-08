# Taxonomy and classification rules

**Project:** ALI MOOJID AI COMMANDS ENCYCLOPEDIA  
**Owner credit:** فكرة المهندس علي موجد عباس

The catalog uses two independent classification dimensions:

- `type`: broad editorial category used by the interface.
- `command_class`: operational shape of the entry.

Never infer that a record is official merely because its syntax starts with `/`, `@`, `!`, or resembles a CLI command.

## Record types

| type | Meaning | Is it built in? |
|---|---|---|
| `official` | Supported by a direct vendor reference or a vendor-maintained command surface | Yes, for the specified product/surface/version, subject to prerequisites |
| `official-claimed` | A community source claims native behavior, but a direct vendor source has not been attached | Unverified; do not assume |
| `community` | Community-authored macro, prompt shortcut or convention | No, unless configured independently |
| `prompt-term` | Single word/operator used to steer a model | Not a software command |
| `prompt-template` | Reusable multi-part prompt with placeholders | No; copy, adapt and submit as natural language |
| `ui` | UI label, menu item or action described by a catalog | Not necessarily an input command |
| `alias` | Alternate spelling or synonym for another entry | Depends on the target |
| `custom` | User/workspace-defined shortcut | Only after configuration |

## command_class values

Recommended values:

- `slash-command`: command entered in a product's slash-command surface.
- `cli-command`: terminal executable or subcommand.
- `cli-flag`: command-line option/flag.
- `input-syntax`: special input syntax such as file inclusion or shell passthrough.
- `keyboard-shortcut`: key combination.
- `ui-action`: button, menu item or command-palette action.
- `community-shortcut`: community-defined shortcut.
- `custom-command`: user- or workspace-defined command.
- `prompt-term`: one prompt word or instruction operator.
- `prompt-template`: copy-ready prompt with variables.
- `alias`: alternate name for a canonical record.
- `unverified-claim`: native-command claim awaiting vendor confirmation.

## Evidence levels

1. **Vendor documented** — direct vendor documentation or vendor-maintained reference.
2. **Vendor surface observed** — directly observed in the product UI/runtime, with product and version recorded.
3. **Community documented** — a community repository or guide describes it.
4. **Unverified claim** — a source labels it official/native without a verifiable vendor reference.
5. **Editorial template** — original reusable instruction, not a product feature.

The current `verification` field carries the human-readable evidence note. A future schema revision should normalize this to a stable `verification_level` field and add `checked_at`, `product_version`, `platform_url`, and `availability_notes`.

## Duplicate policy

Do not remove a repeated string solely because its text matches. Preserve separate records when product, surface, arguments, prerequisites, version or behavior differ. Exact lexical counts are not semantic deduplication.

## Minimum required fields for new entries

`id`, `command`, `platform`, `surface`, `type`, `command_class`, `description_en`, `source_name`, `source_url`, `source_kind`, `verification`, and `version`.

For vendor-native commands, include at least one direct `official_docs` URL. For a community shortcut, cite the originating repository/page and state that configuration may be required. For prompt templates, include variables/placeholders and mark the record as non-native.
