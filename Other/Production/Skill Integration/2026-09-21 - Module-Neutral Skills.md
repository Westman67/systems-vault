---
title: Module-Neutral Skills
type: maintenance-report
status: complete
date: 2026-09-21
---
# Module-Neutral Skills

All 16 vault-related skills now resolve the selected system/module explicitly, without a fixed system allowlist or Pulmonary source/picture defaults. Changes are synchronized across project-local Claude/Codex skills and both global runtimes.

## Changes
- Resolve the content root from user/project context and verified vault structure, not a hardcoded Desktop path. The Desktop folder has been renamed to Systems Vault; these skills do not depend on either its old or new absolute name.
- Accept any upcoming course module. Preserve its actual lecture IDs and titles, including numeric-only and multipart identifiers. Repeated IDs in different systems remain separate scopes.
- Use exact manifest sources, explicitly supplied source files/directories, or a verified mapping for the selected system. Ask for missing locations instead of falling back to another module's materials.
- Resolve picture and quiz libraries independently. Removed fixed Pulmonary picture-library paths and automatic Desktop Picture Quiz locations.
- Removed the old collection-specific quiz inventory and generalized distractor taxonomy selection. Medical examples remain illustrative, not mandatory subject coverage.
- Generalized schema/path examples and historical maintenance wording. The legacy name `cardio-photos` remains available for compatibility but routes by the selected module; use `integrate-photos` or `pictures-by-lecture` for new requests.
- Added an exact `--system` filter to the source mapper and a cross-system collision guard to picture selection. A destination already recorded for another system is rejected without changing its manifest.
- New-module lecture intake creates only needed artifacts. It does not depend on an existing Pulmonary workflow or silently create missing source libraries.
- Retained notes-only lecture outputs, immutable sources, evidence-based routing, and explicit opt-in for web image gathering.

## Validation
- All 16 skills passed the frontmatter/scaffold validator and relative-reference checks.
- All 24 Python helpers passed syntax checks; shell helpers also passed syntax checks.
- Ten isolated behavioral checks passed using Renal, Neurology, Endocrine, and an arbitrary Future Block, including repeated lecture IDs, unknown-module rejection, same-system reruns, and cross-system picture-destination rejection.
- The general vault checker passed at the renamed location, checking 510 scoped Markdown files. This was structural validation, not a medical audit or a full lecture-processing run.
- All synchronized skill copies match by file hashes. Existing study content, media, and production files were preserved unchanged.

Backup and detailed test logs: `/Users/chriselwell/.local/share/vault-skill-backups/20260921-185910-module-portability/`.

Updated skills are available on the next discovery turn; start a fresh conversation if a client still displays cached descriptions. No commit was created.
