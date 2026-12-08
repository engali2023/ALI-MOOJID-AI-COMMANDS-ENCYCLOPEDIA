# Quality policy and expansion roadmap

## Snapshot — 2026-12-08

- Total records: 2621
- Case-insensitive distinct command strings: 1810
- Vendor-documented records with direct vendor evidence: 698
- Unverified native-command claims: 125
- Community shortcuts: 1417
- Prompt vocabulary terms: 347
- Reusable prompt templates: 24

Counts are records, not unique capabilities. Availability depends on product, exact surface, version, account, region, permissions and rollout.

## Verification policy

A record is `official` only when a direct vendor documentation URL or vendor-maintained command surface/source implementation is attached. Community descriptions alone do not establish native status. Community claims without direct vendor evidence are classified `official-claimed`.

Gemini CLI and Codex TUI records are tied to vendor-maintained documentation/source. GitHub Copilot app records are tied to GitHub documentation. Codex desktop composer claims remain unverified in this snapshot.

## Quality gaps

1. Translate legacy imported descriptions into Arabic; the interface currently falls back to English where Arabic is blank.
2. Normalize `command_class` for all imported records.
3. Add structured evidence level, checked date, product version, platform URL and availability notes.
4. Recheck vendor commands regularly for renames, removals and new prerequisites.
5. Add keyboard shortcuts only from vendor references, including OS-specific variants.
6. Expand coverage systematically across Claude Code, Cursor, Windsurf, VS Code AI features, Microsoft Copilot, image/video generation tools and major AI applications.
7. Expand professional prompt templates with variables, output schemas and evaluation criteria.
8. Run the Python validator before every release and add link checks plus interface tests.

## Release gates

- Exact product and surface are named.
- Syntax and arguments are accurate.
- Type and command class are correct.
- Source and evidence are explicit.
- No unsupported official claim remains.
- Arabic and English descriptions are completed where practical.
- JSON, IDs, source counts and interface behavior pass validation.

## Scope

No public source can guarantee a complete worldwide inventory of commands. Private workspaces, regional rollouts, experimental features, plugins and custom shortcuts make absolute completeness impossible. Maintain this as a versioned, sourced encyclopedia.
