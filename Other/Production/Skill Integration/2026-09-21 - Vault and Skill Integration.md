---
title: Systems Vault — Vault and Skill Integration
type: maintenance-report
status: complete
date: 2026-09-21
---
# Systems Vault — Vault and Skill Integration

## Inventory

Inspected on 2026-09-21 at 18:35 EDT. The repository was clean before this work; its latest commit was `33337e0` (integrated pulmonary/cardiovascular EKG review).

| Area | Existing Markdown notes | State |
|---|---:|---|
| Pulmonary | 186 | 38 canonical detailed lecture notes and 38 lecture manifests; 72 Concepts, 40 Drugs, 14 Integration notes; running/comprehensive guides and 5 completed Topics |
| Cardiovascular | 307 | Imported review library: 250 Concepts, 26 drug references, 17 Integration notes, running/comprehensive guides and 5 completed Topics; no processed lecture manifests |
| Renal | 2 | System hub and lecture index; scaffold only |
| Cardiorespiratory Formative | 13 | Cross-system review collection |

All 150 external-source records in the 38 Pulmonary lecture manifests point to existing paths. This was an existence check, not a fresh source-hash or medical-content audit.

Recent history confirms migration to the system-based layout, import of the Cardiovascular review library, addition of the formative collection and Renal scaffold, reconciliation of external artifact metadata, and deliberate removal of `obsidian-to-slides`.

## Current workflow

- Canonical paths are `<system>/Lecture/`, `<system>/Study Material/`, and `<system>/Other/`.
- New lecture intake is notes-only: one canonical detailed note, source provenance, lecturer-emphasis/organism routing, and justified retrieval layers. No automatic enriched RLS, authoring PPTX, assembled PDF, or parallel lecture hub.
- Pictures by Lecture and RLS Picture Quiz extraction are separate visual handoffs. Licensed web gap filling requires an explicit user request.
- End-of-system completion uses existing running notes; historical/imported collections must not be treated as fully processed prospective lecture sets without evidence.

## Skills reintegrated

The 14 repository skills were identical across the initial Claude/Codex project mirrors, but their global installations were outdated or incomplete. The maintained standalone image-curation skill and a modernized cardiovascular-photo compatibility entry point were included, yielding **16 synchronized skills**:

- Lecture workflow: `vault-complete`, `lecture-to-obsidian-vault`.
- Completion/synthesis: `complete-system`, `complete-study-guide`, `complete-topics`, `build-synthesis-notes`.
- Maintenance: `vault-cleanup`, `vault-fact-check`.
- Visuals: `pictures-by-lecture`, `integrate-photos`, `rls-picture-quiz-extractor`, `build-medical-picture-quiz`, `web-image-gathering`, `curate-image-folder`, `cardio-photos`.
- Explicit historical maintenance only: `batch-pdf-study-decks`.

Updated both project mirrors (`.agents/skills`, `.claude/skills`) and global installations. Claude has all 16 under `~/.claude/skills`. Codex retains its existing split discovery layout: 13 under `~/.agents/skills`, and the 3 standalone picture/curation skills under `~/.codex/skills`, without same-name duplicates across those two global directories.

Corrections include old Study Guide/Topic/Integration/Production/media paths, completed-Topic filenames, a malformed photo-destination example, contradictory automatic web-gathering wording, and helper commands that assumed the wrong working directory. The source mapper now finds canonical detailed lecture notes, reports their authoritative manifests rather than substituting fuzzy source matches, and fails clearly on missing notes/manifests. Its historical resumable-checklist helper remains explicitly historical-only.

`cardio-photos` now routes to current scoped photo workflows rather than obsolete module/deck destinations. The two global `obsidian-to-slides` installations were archived outside skill discovery, honoring the repository's explicit retirement. Plugin-managed caches and unrelated skills were not changed.

## Root distinction

Content/repository root: `/Users/chriselwell/Desktop/Pulm Vault/Systems Vault`.

Obsidian's registered open vault at inspection was **Pulm Vault**, the enclosing `/Users/chriselwell/Desktop/Pulm Vault` directory. Added `AGENTS.md` and `CLAUDE.md` at both levels to distinguish content-root paths from app-relative paths. No vault relocation, app-settings change, or bulk link rewrite was performed.

For a clean standalone Systems Vault experience, open the nested Systems Vault directory as an Obsidian vault. Until then, app-relative operations from the outer vault require the `Systems Vault/` prefix. Always recheck live app state rather than assuming this remains unchanged.

## Validation and preservation

- All 16 skills passed the skill frontmatter/scaffold validator; relative Markdown references resolved.
- All 24 Python helpers parsed; shell helpers passed syntax checks.
- The changed source mapper passed isolated canonical-scope, manifest-routing, no-match, and missing-manifest tests.
- Eight globally installed checker/wrapper entry points passed startup checks.
- Project and installed skill copies match byte-for-byte by file hashes.
- The read-only general vault checker passed (510 scoped Markdown files at validation time, including the two new root instruction files). This is structural validation, not medical verification or full per-lecture visual QA.
- All **1,661 pre-existing content, media, and production files** remained byte-for-byte unchanged.
- No commits were created. Source documents, pictures, Anki, and external services were not modified.

## Backup and reload

Backup and validation logs: `/Users/chriselwell/.local/share/vault-skill-backups/20260921-183111/`.

This contains all five pre-change skill roots (excluding Codex's untouched built-in `.system` directory), archived replaced/retired global folders, file hashes, validation results, and the integration inventory. Restore only the intended skill directories if needed; do not apply it over study notes.

Updated skills are available for the next turn's discovery. If an existing Claude/Codex conversation still shows old skill descriptions, start a fresh conversation or reload that client.
