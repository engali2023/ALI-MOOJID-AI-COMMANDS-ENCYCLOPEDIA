# Contribution guide

## Before adding a record

1. Search the catalog for the same syntax and aliases.
2. Decide whether this is a product command, CLI flag, keyboard shortcut, UI action, community macro, prompt term or prompt template.
3. Identify the exact product and surface.
4. Prefer a direct vendor source for official classification.
5. Record source URL, version/date checked and prerequisites.

## Classification

- Use `official` only with a direct vendor URL or vendor-maintained implementation.
- Use `official-claimed` when a secondary source claims native behavior but vendor evidence is absent.
- Use `community` for community-created prompt shortcuts and macros.
- Use `prompt-term` for a single instruction token or vocabulary term.
- Use `prompt-template` for multi-part natural-language templates with placeholders.
- Use `ui` for visible controls and menu actions.
- Use `alias` for alternate names; preserve the canonical record.

## Quality requirements

- Provide Arabic and English descriptions.
- Never invent a command example, product version or availability note.
- Keep source attribution intact.
- Preserve contextually meaningful duplicates.
- Add official_docs only when the URL directly supports the record.
- Update computed metadata and source counts after edits.

## Validate

From the repository root:

```bash
python scripts/validate_catalog.py
```

Do not publish a release while the validator reports errors.
