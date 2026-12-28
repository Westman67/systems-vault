# Systems Vault Workflow Instructions

This directory (`/Users/chriselwell/Desktop/Systems Vault/Systems Vault`) is the canonical content and Git root for the multi-system medical school Obsidian vault.

## Scope & completed systems
- Workflows are **module-neutral**: accept any future course block without hardcoded system allowlists, lecture prefixes, or image paths. Resolve the new block's exact name, external source root, and external pictures root explicitly.
- Completed blocks (9 systems, 339 lectures): **Cardiovascular** (45 lectures), **Pulmonary** (39 lectures), **Renal** (41 lectures), **Repro** (36 lectures), **Endo** (47 lectures/Bricks: E0–E25, E27–E32, E34–E36, EX.1–EX.12), **Heme-Onc** (26 lectures), **Neuro-Psych** (43 lectures), **Immunology** (24 lectures), and **Microbiology** (38 lectures).
- Keep all professor source files (RLS, Lecture Slides, transcripts, Scholar Rx Bricks) **external and read-only**.

## Next-block lean 5-layer architecture (mandatory for all new blocks)
See `Other/Next-Block Blueprint.md` for full templates. Avoid duplicating content across 15+ layers:
1. **Canonical Lecture Notes** (`<System>/Lecture/<ID> <Title> - Detailed Notes.md`, flat folder):
   - **Word budget:** target **≤3,500 words** per lecture (dense, exam-focused synthesis; omit speaker bios, learning-objective lists, and meta-commentary about deck revisions).
   - **Bolding budget:** **≤15–20% of text** — bold only key terms, thresholds, discriminators, and high-yield exam cues (never full 30-word sentences).
2. **Exam Maps & Fast Review** (`<System>/Study Material/Study Guide/`):
   - `Lectures in One Minute.md` (**strictly ≤100 words / 3–5 bullets per lecture**).
   - `Quiz N Study Map.md` & `Final Study Map.md` (scoped by `exam_unit` + lecturer emphasis ledgers).
   - `Emphasized Exam Content.md`.
3. **Side-by-Side Comparators** (`<System>/Study Material/Conditions/` & `Drugs/`):
   - Organ-grouped `Conditions/Comparator/Condition Comparators.md` + sub-sheets and `Conditions/Conditions Quick HY Review.md`.
   - **Conditions scope:** Inventory **`Core` and `Comparator` conditions only** (exclude `Incidental` passing mentions and deduplicate synonyms to one canonical entry). Do not generate 50k+ word alphabetical encyclopedia dumps.
   - `Drugs/Drug Comparator.md` (+ optional `Hormone Comparator.md`). Prefer **class-level drug entries** over near-identical per-drug copies; every pharmacology lecture must route into the Drug layer.
4. **Curated Integration Pathways** (`<System>/Study Material/Integration/`):
   - Cross-lecture reasoning pathways covering **every exam unit/week** (especially late-block/final-heavy weeks). Empty Integration folders or unresolved hub candidates **fail** end-of-block validation.
5. **Final Comprehensive Study Guide** (`<System>/Study Material/Study Guide/Comprehensive Study Guide.md`):
   - Built once at end of block (deduplicated, topic-organized). Do not keep parallel stale `Running` + `Completed` duplicates across Topics/Concepts/Drugs unless explicitly requested.

## Naming, frontmatter & media standards
- **Clean unprefixed study filenames & explicit full-path wikilinks:** Keep `<System> Hub.md` prefixed for top-level navigation, and keep `Other/` archive files intact. Inside `<System>/Study Material/` and `<System>/Lecture/Lecture Index.md`, omit redundant `<System> - ` prefixes and `Completed` suffixes/subfolders, collapse single-document subfolders directly to `Study Material/<Category>.md` (such as `Concepts.md`, `Mnemonics.md`, `Organisms.md`), add the legacy prefixed title under frontmatter `aliases:` for Quick Switcher search, and link to any shared-basename note using its full content-root path (`[[<System>/Study Material/Study Guide/Comprehensive Study Guide|Comprehensive Study Guide]]`, using `\|` inside Markdown tables).
- **Unified frontmatter** (registered in `.obsidian/types.json`):
  `title`, `type`, `system`, `lecture_id`, `status`, `exam_unit`, `exam_priority`, `cssclasses: [study-guide]`, `source_manifest`.
- **CSS:** Use `cssclasses: [study-guide]` (supported by `.obsidian/snippets/study-guide.css`, which remains backward-compatible with legacy `renal-guide`).
- **Media optimization:** Keep uncompressed originals external. Every image copied into `<System>/Other/Media/<ID>/` MUST be saved as **WebP (quality 85, max 1,800 px longest side)**.
- **Figure layout:** Keep study-guide figures responsive: pair related images as a two-column image table (images in the header row with `|330`-style embeds, captions in the next row) so they sit 2 wide on a wide pane and stack to 1 wide on a narrow pane (handled by `study-guide.css`). Notes should also run full width (`readableLineLength` is off).
- **Live Views:** Use Obsidian Bases in `Other/Bases/` instead of manually maintaining static tables wherever possible.

## Skill routing
- Prefer project-local overrides in `../.claude/skills/` when present, otherwise use synced Skillshare skills. When both a local skill and a namespaced cloud copy are visible, select the exact unnamespaced skill named in these instructions unless the user explicitly requests a cloud copy.
- Core lecture intake: `vault-complete`, `conditions-mentioned`, `integrate-photos`, `vault-fact-check`.
- End-of-block synthesis: `complete-system`, `complete-study-guide`, `build-synthesis-notes`, `medical-vault-control-center`.
- Visual extraction & quizzes: `lecture-visual-extractor` (or `rls-picture-quiz-extractor`), `pictures-by-lecture`, `build-medical-picture-quiz`, `build-standalone-exam-quiz-v2`, `quiz-question-quality-audit`. (`web-image-gathering` is opt-in only.)
- See `Other/Production/Skill Integration/Skillshare Patch and Consolidation Guide.md` for global skill alignment.

## Mnemonics & Clinical Pattern Supplements
- Full First Aid 2023, GuruPrep, and First Aid CPR / Cases mnemonic lists live in `<System>/Study Material/Mnemonics.md` (and `Other/Mnemonics/Vault - Mnemonics - General Topics.md` for topics with no system folder). Every row has a source tag.
- Lecture notes may carry a `## Mnemonics` section (≤5 entries, source-tagged) and an optional collapsed `> [!tip]- Clinical pattern supplement (External: FA CPR / FA Cases)` callout (≤4 bullets) ONLY when the supplement strictly adds non-redundant exam pattern value and **never contradicts professor lecture sources**. Source library: `~/Desktop/Everything Else/USMLE Step 1 Mneumonics/` (`Step_1_Mnemonics_GuruPrep.csv`, `Step_1_Mnemonics_First_Aid_2023.csv`, `Step_1_Mnemonics_FA_CPR_and_Cases.csv`, `Clinical_Patterns_and_Cases_Index.json`, read-only).

## Git & Obsidian boundaries
- This directory is a Git repository (`.gitignore` excludes heavy media/binaries and volatile Obsidian state). Commit clean milestones when requested.
- Move/rename notes through Obsidian's link-aware FileManager/CLI when live; never bulk-rewrite historical blocks unless requested.
