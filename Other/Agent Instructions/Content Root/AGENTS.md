# Systems Vault workflow instructions

This directory is the canonical content and Git root for the multi-system medical vault.

## Scope and layout
- The skill workflows accept any future module without a fixed system allowlist. Resolve its exact name and sources explicitly; never inherit another module's lecture IDs or image library.
- Systems currently include Pulmonary, Cardiovascular, Renal, Repro, and Endo; Cardiorespiratory Formative is a separate cross-system review collection.
- Use `<system>/Lecture/`, `<system>/Study Material/`, and `<system>/Other/`. Read `.agents/skills/vault-complete/references/artifact-contract.md` before creating lecture outputs.
- Pulmonary has source-backed detailed lecture notes. Cardiovascular is an imported review library with no processed lecture manifests; do not invent missing lecture provenance or apply prospective completion requirements to it as though lecture intake had run. Renal and Repro have processed lecture manifests.
- Endo is a scaffold with no processed lectures. Its lecture IDs are E0.1, E0.2, E1, E2, and EX.1 to EX.6, and later lectures get IDs when their slides arrive. Current sources are in `/Users/chriselwell/Desktop/Desktop Download/`, with new lectures to come in `/Users/chriselwell/Desktop/Endo/`. Study-visual exports go under `/Users/chriselwell/Desktop/Endo Pictures/Lecture Slides/<lecture-id>`, and manual Picture Quiz captures are expected under `/Users/chriselwell/Desktop/Picture Quiz/Endo/`. The `conditions-mentioned` scripts only recognize `R`-prefixed lecture IDs, so extend them before building Endo conditions.
- Preserve course teaching and user corrections. Ordinary lecture processing produces one canonical detailed note plus justified retrieval layers, not an enriched RLS, PPTX, or slide deck. Source documents remain external and read-only.

## Skill routing
- Use the project-local skills in `.agents/skills` (Codex) or `.claude/skills` (Claude); matching copies are maintained for both.
- Full lecture intake: `vault-complete`; `lecture-to-obsidian-vault` is a compatibility router.
- End-of-system review: `complete-system`, `complete-study-guide`, `complete-topics`, and `build-synthesis-notes`.
- Existing-note maintenance: `vault-cleanup` and `vault-fact-check`.
- Visual workflows: `pictures-by-lecture`, `integrate-photos`, `rls-picture-quiz-extractor`, `build-medical-picture-quiz`, and `curate-image-folder`. `cardio-photos` routes to the current scoped visual workflows.
- `web-image-gathering` requires an explicit request for licensed web gap filling. It is not automatic in ordinary lecture processing.
- `batch-pdf-study-decks` is only for explicitly requested historical-artifact maintenance. `obsidian-to-slides` was retired; do not restore it during sync.
- Older plugin-bundled lecture skills do not define this project's current architecture. Do not edit plugin caches to maintain local workflows.

## Filesystem and Obsidian boundaries
- Resolve filesystem paths absolutely. Do not assume the shell working directory is this content root.
- Verify the active Obsidian vault before app operations. If the content root is nested inside the open vault, derive the app-relative prefix from their verified paths; when this directory itself is open as a vault, no prefix is needed. Manifest paths remain relative to this content root.
- Move/rename notes, folders, and media only through Obsidian's link-aware FileManager/CLI. Prefer Obsidian trash for requested deletions. Report unavailable app operations instead of falling back to filesystem moves.
- Do not relocate the vault, bulk rewrite links, alter external sources, or commit changes unless requested.
