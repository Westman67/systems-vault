---
title: Skillshare Patch and Consolidation Guide
type: maintenance-report
system: Vault
status: active
date: 2026-12-16
cssclasses:
  - study-guide
---

# Skillshare Patch & Consolidation Guide (Post-Endo Optimization)

> [!info] Why this guide exists
> Project-local overrides for the 5 core vault skills are already installed in `/Users/chriselwell/Desktop/Systems Vault/.claude/skills/` so Claude Code / Claudian pick up the leaner next-block rules immediately inside this workspace. Use this guide from your terminal (or a Skillshare-enabled session) to sync the same rules into your global `~/.config/skillshare/skills/` library and prune duplicate skills before the next block starts.

---

## 1. Exact Rule Patches for Global Skills (`~/.config/skillshare/skills/`)

You can either copy the project-local overrides from `/Users/chriselwell/Desktop/Systems Vault/.claude/skills/` directly into `~/.config/skillshare/skills/` (reviewing against any custom helper scripts you want to keep), or patch each global `SKILL.md` with the exact rules below:

### A. `vault-complete`
1. **Lean 5-layer target:** Route each lecture into:
   - Canonical detailed note (`<System>/Lecture/<ID> <Title> - Detailed Notes.md`, flat folder)
   - `<System> - Lectures in One Minute.md`
   - `<System> - Emphasized Exam Content.md` (when lecturer emphasis exists)
   - `<System> - Condition Comparators.md` / organ comparator sheet (Core & Comparator conditions)
   - `<System> - Drug Comparator.md` (mandatory for *every* lecture teaching pharmacology; class-level entries preferred over near-identical per-drug files)
   - Optional cross-lecture `Concepts/` note only when synthesizing ≥2 lectures.
   - Do **not** auto-generate parallel `Running Topics` + `Completed Topics` duplicates or individual per-drug clones (e.g., 3 separate SGLT2i files).
2. **Hard formatting & length budgets:**
   - Detailed lecture note target: **≤3,500 words** (omit speaker bios, raw LO bullet lists, and deck-revision meta-commentary).
   - Bolding budget: **≤15–20% of text** (bold discriminators, thresholds, targets, and exam cues — never whole 30-word sentences).
   - `Lectures in One Minute`: **≤100 words / 3–5 bullets per lecture**.
3. **Zero basename collisions:** Prefix every system-level file with `<System> - ` (`<System> - Lecture Index.md`, `<System> - Comprehensive Study Guide.md`, `<System> - Drug Comparator.md`, etc.).
4. **Unified frontmatter & CSS:** Emit `title`, `type`, `system`, `lecture_id`, `status`, `exam_unit`, `exam_priority`, `cssclasses: [study-guide]`, `source_manifest`.
5. **Exam Study Maps:** Add an explicit `exam_unit` tag (`Quiz 1`, `Quiz 2`, `Final`) at intake so `<System> - Quiz N Study Map.md` and `<System> - Final Study Map.md` generate cleanly from manifests + emphasis ledgers.

### B. `conditions-mentioned`
1. **Scope filter:** Include **`Core`** and **`Comparator`** conditions only in the main review and comparator sheets. Drop `Incidental` passing mentions (or list them as a compact comma-separated footnote only if requested).
2. **Strict canonical deduplication:** Never emit two separate review headings for synonyms (e.g., `Addison disease` vs `Primary adrenal insufficiency` vs `Adrenal insufficiency`).
3. **Output format:** Prioritize organ-grouped **Condition Comparators** + **`<System> - Conditions Quick HY Review.md`** instead of a 40k–60k-word alphabetical `Conditions Index` + `Conditions Study Review`.
4. **Compact links:** When citing lectures in an index, link once per canonical entry without repeating 15-word display paths for alias rows.

### C. `complete-system`
1. **Lean 3-output completion:** Finalize into **(1) `<System> - Comprehensive Study Guide.md`**, **(2) `Integration/` pathways**, and **(3) refreshed Comparators (`Drug`, `Condition`, `Quick HY`)**. Skip generating redundant `Completed/` roll-ups for Topics/Concepts/Drugs unless explicitly requested.
2. **Close silent "green check" bugs (hard validation gates):**
   - **Pharmacology gate:** Cross-check every lecture manifest with pharmacology teaching against `<System> - Drug Comparator.md` / `Drugs/`. Fail validation if an entire lecture's drug classes (e.g., Pituitary/Thyroid/Bone/Adrenal steroids) were never routed.
   - **Integration gate:** Scrape unresolved candidates from `<System> Hub.md` and verify every `exam_unit` / week has integration coverage or an explicit waiver in `integration-resolution.json`. **An empty `Integration/` folder can never report `validated`.**
   - **Hub & Index freshness gate:** Auto-update `<System> Hub.md` (promote Final review, remove stale Quiz 1/2 banners) and `<System> - Lecture Index.md` (clear stale `Draft` labels).

### D. `medical-vault-control-center`
1. **De-noise handoffs:** Roll `manual Picture Quiz captures supplied/pending` and `optional visual gaps` into a single **1-row-per-system summary table** instead of 100+ individual handoff rows. Separate guide-only / RxBrick units (which have no RLS) from RLS lectures.
2. **Honest layer counts:** Show exact counts (`0 notes`, `3 notes`, etc.) for `Concepts`, `Drugs`, and `Integration` instead of bare `validated`.
3. **Collapsible manifest tables:** Put per-system lecture tables inside `> [!note]-` callouts so the Dashboard opens directly to Vault Overview + Actionable Attention.

### E. `integrate-photos` & `lecture-visual-extractor`
1. **WebP-in-vault rule:** Keep uncompressed high-res PNG originals in the external Pictures folder (`/Users/chriselwell/Desktop/<System> Pictures/...`).
2. Whenever copying images into `<System>/Other/Media/<ID>/`, automatically resize to **≤1,800 px** on the longest side and encode as **WebP (`quality=85, method=4`)**. Reject unoptimized PNGs > 500 KB inside `Other/Media/`.

---

## 2. Skillshare Consolidation & Archiving Candidates

You currently have **~30 medical-school/Obsidian skills** with heavy overlap. Archiving or merging the duplicates below will speed up skill discovery and prevent agents from misrouting:

| Category | Keep (Active) | Archive / Retire Candidates |
|---|---|---|
| **Core Vault Pipeline** | `vault-complete`, `conditions-mentioned`, `integrate-photos`, `vault-fact-check`, `complete-system`, `complete-study-guide`, `build-synthesis-notes`, `medical-vault-control-center` | `complete-topics`, `complete-concepts`, `complete-drugs`, `complete-integration` *(only needed if you still want legacy roll-ups)* |
| **Lecture Condensation** | Pick **1** primary (recommend `medical-lecture-condensation-with-tables`) | `medical-lecture-condensation`, `medical-lecture-table-condensation` |
| **Slide / Enrichment Decks** | Pick **1–2** you actually use (e.g., `rls-enrichment-slides` + `artifact-template-rls-enrichment-decks-design-system`) | `onenote-slide-additions`, `artifact-template-comprehensive-medical-review-deck`, `google-slides-study-guide`, `lecture-slide-retrofit-audit` *(unless actively retrofitting old decks)* |
| **Visuals & Quizzes** | `lecture-visual-extractor`, `pictures-by-lecture`, `build-medical-picture-quiz`, `build-standalone-exam-quiz-v2`, `quiz-question-quality-audit`, `web-image-gathering` (opt-in) | `rls-picture-quiz-extractor` *(subset of `lecture-visual-extractor`)*, `curate-image-folder` *(keep if used outside med school)* |

### Quick terminal workflow (after Endo exam)
```bash
# 1. Inspect current synced skills
skillshare list

# 2. Check diff between project-local overrides and global copies
diff -ru "/Users/chriselwell/Desktop/Systems Vault/.claude/skills/vault-complete" \
         "$HOME/.config/skillshare/skills/vault-complete"

# 3. After updating ~/.config/skillshare/skills/ and archiving unused duplicates:
skillshare sync
```
