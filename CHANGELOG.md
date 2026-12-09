# Changelog

This project follows [Semantic Versioning](https://semver.org/) for the dataset:

- **Major** (2.0.0): breaking schema changes, such as renamed or removed columns or a changed intent set.
- **Minor** (1.1.0): templates, intents or slot types added, or new formats.
- **Patch** (1.0.1): fixes to wording, labels or examples, with no schema change.

## [1.0.0] - 2026-12-09

### Added
- 848 question templates across 30 intents.
- `slots` and `example` columns for every template.
- Formats: CSV, JSON, JSONL, TXT, MD, plus `intents` and `slot_types` references.
- `scripts/build.py` to regenerate the formats and check the slots.
