---
title: Next-Block Blueprint
type: workflow-blueprint
system: Vault
status: active
cssclasses:
  - study-guide
---

# Next-Block Blueprint (Lean 5-Layer Architecture)

> [!info] Purpose
> Standard operating blueprint for every new medical-school block starting after Endo. Designed to cut word bloat by ~60%, eliminate filename collisions, keep vault media under ~100 MB per block, and ensure end-of-block validation catches real gaps.

## 1. Folder & Naming Layout (`<System>` = e.g., `GI`, `Neuro`, `Heme`)

Every non-unique filename carries the **`<System> - `** prefix so Quick Switcher (`Cmd+O`), Omnisearch, and wikilinks never collide across blocks.

```text
<System>/
├── <System> Hub.md
├── Lecture/
│   ├── <System> - Lecture Index.md         (embeds Vault Lectures.base filtered to this system)
│   └── <ID> <Title> - Detailed Notes.md    (flat files; no per-lecture subfolders)
├── Study Material/
│   ├── Study Guide/
│   │   ├── <System> - Comprehensive Study Guide.md
│   │   ├── <System> - Lectures in One Minute.md
│   │   ├── <System> - Emphasized Exam Content.md
│   │   ├── <System> - Quiz 1 Study Map.md
│   │   └── <System> - Final Study Map.md
│   ├── Conditions/
│   │   ├── <System> - Condition Comparators.md
│   │   ├── <System> - Conditions Quick HY Review.md
│   │   └── Comparator/
│   │       └── <System> - <Organ/Subtopic> Disorders.md
│   ├── Drugs/
│   │   ├── <System> - Drug Comparator.md
│   │   └── <Class Name>.md                 (class-level notes only; no per-drug duplicates)
│   ├── Concepts/
│   │   └── <Cross-Lecture Mechanism>.md    (only when synthesizing 2+ lectures)
│   └── Integration/
│       └── <Cross-Domain Pathway>.md       (must cover EVERY week/exam unit)
└── Other/
    ├── Media/<ID>/*.webp                   (WebP q85, max 1800px; originals stay external)
    └── Production/<ID> - <Title>/lecture-manifest.json
```

**Layers deliberately retired for new blocks (unless explicitly requested):**
- Alphabetical 50k-word `Conditions Index` & `Conditions Study Review` (replaced by Core/Comparator-only `Condition Comparators` + `Conditions Quick HY Review`).
- Parallel `Topics/` + `Topics/Completed/` + `Concepts/Completed/` + `Drugs/Completed/` duplicate roll-ups (keep one canonical living surface per role).

## 2. Hard Budgets (Enforced During `vault-complete`)

| Artifact | Target Budget | Rule |
|---|---:|---|
| Detailed Lecture Note | **≤3,500 words** | Synthesize slides + transcript tightly; omit speaker bios, raw LO bullet lists, and deck-revision meta-notes. |
| Bold formatting | **≤15–20% of text** | Bold only discriminators, thresholds, drug targets, and exam cues — never whole sentences. |
| Lectures in One Minute | **≤100 words / lecture** | 3–5 razor-sharp bullets per lecture (so 40 lectures = ~4,000 words, readable in ~15 min). |
| Conditions inventory | **Core + Comparator only** | Skip `Incidental` passing mentions; merge synonyms strictly to one canonical heading. |
| Drug notes | **Class-level + Comparator** | Every pharmacology lecture MUST route its drug classes into `<System> - Drug Comparator.md` (and class cards if needed). |
| Vault images | **WebP q85, ≤1,800 px** | Keep lossless PNGs in external Pictures folders; embed WebP copies inside `<System>/Other/Media/`. |

## 3. Unified Frontmatter Template

All properties below are registered in `.obsidian/types.json` and power the live Obsidian Bases in `Other/Bases/`.

```yaml
---
title: G1 - Esophageal Physiology - Detailed Notes
type: detailed-lecture-note   # system-hub | detailed-lecture-note | study-guide | study-map | comparator | concept | drug | integration
system: GI
lecture_id: G1
status: complete              # draft | complete | archived
exam_unit: Quiz 1             # Quiz 1 | Quiz 2 | Final
exam_priority: high           # high | medium | low
cssclasses:
  - study-guide
source_manifest: GI/Other/Production/G1 - Esophageal Physiology/lecture-manifest.json
---
```

## 4. End-of-Block Validation Gates (No More Silent Green Checks)

Before marking a block complete in [[Medical School Dashboard|Medical School Dashboard]]:
1. **Pharmacology completeness gate:** Every lecture manifest tagged with pharmacology/drug teaching must have ≥1 routed entry in `<System> - Drug Comparator.md` (or `Drugs/`).
2. **Integration coverage gate:** Every `exam_unit` / week listed on `<System> Hub.md` must have its integration candidates either built in `Integration/` or explicitly waived with rationale in `integration-resolution.json`. An empty `Integration/` folder **cannot** pass as `validated`.
3. **Link & media gate:** Zero broken wikilinks, zero ambiguous bare wikilinks, zero unoptimized `.png` > 500 KB inside `Other/Media/`.
4. **Hub freshness gate:** Update `<System> Hub.md` after every exam unit (never leave Quiz 2 highlighted during Final week).

## 5. Live Vault Views (Obsidian Bases)

- [[Other/Bases/Vault Lectures.base|Vault Lectures]] — filterable table of all canonical lectures across every system (by system, exam unit, and status).
- [[Other/Bases/Study Material Tracker.base|Study Material Tracker]] — hubs, guides, comparators, integration pathways, concepts, and drugs across the vault.
- Global skill alignment checklist: [[Other/Production/Skill Integration/Skillshare Patch and Consolidation Guide|Skillshare Patch & Consolidation Guide]].

## 6. Handoff & Step 1 Review Standard (Endo+)

> [!tip] Shareable, Self-Contained Block Standardization
> - **Primary goal:** Produce a clean, self-contained Obsidian vault tuned for Step 1 review and easy handoff to another student.
> - **Zero personal paths in public notes:** Never leave `/Users/...` local filesystem paths in public study notes; external source paths belong strictly in `Other/Production/` manifests.
> - **Completed-block target surfaces:** `<System> Hub`, flat `Lecture/` notes, `<System> - Comprehensive Study Guide`, `<System> - Lectures in One Minute` (≤100 words/lecture), `<System> - Emphasized Exam Content`, `<System> - Condition Comparators` + `Comparator/` sub-sheets + `<System> - Conditions Quick HY Review`, `<System> - Drug Comparator` (+ optional Hormone/Physiology comparator), and populated `Integration/` pathways. Skip backfilling 50k+ word alphabetical `Conditions Index` / `Conditions Study Review` dumps and old Quiz Maps on completed blocks.
> - **Vault hygiene:** Zero basename collisions (`<System> - ` prefixes on all generic/shared filenames), `cssclasses: [study-guide]` across all public notes, and WebP media under `<System>/Other/Media/`.
