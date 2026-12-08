# Release checklist

## Data
- [ ] JSON files parse successfully.
- [ ] All record IDs are unique and stable.
- [ ] Required fields and taxonomy values are valid.
- [ ] Every record has Arabic and English descriptions.
- [ ] Official records have direct vendor evidence, evidence level and checked date.
- [ ] Community and unverified claims are not mislabeled as official.
- [ ] Source counts and metadata are recalculated from the entries array.
- [ ] Meaningful duplicates and provenance are preserved.

## Interface
- [ ] Search matches command, aliases, platform, surface and descriptions.
- [ ] Type, platform, surface, command-class and evidence filters work.
- [ ] Arabic/English switching works for labels and document direction.
- [ ] Mobile and desktop layouts are usable.
- [ ] Source links open the relevant references.
- [ ] Copy/export functions do not alter the source catalog.
- [ ] Empty states and load failures are clear.

## Release
- [ ] Run `python scripts/validate_catalog.py`.
- [ ] Review the README snapshot and changelog.
- [ ] Confirm the published site loads the current data files.
- [ ] Record the release date and material changes.
