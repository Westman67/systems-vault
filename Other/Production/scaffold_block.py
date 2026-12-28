#!/usr/bin/env python3
"""
Scaffold a new medical-school block inside Systems Vault following Next-Block Blueprint.md.

Usage:
  python3 scaffold_block.py "GI" --dry-run
  python3 scaffold_block.py "GI" --external-sources "/path/to/GI/Lectures" --external-pictures "/path/to/GI Pictures"
  python3 scaffold_block.py "Neuro" --update-bookmarks
"""

import argparse
import json
import sys
from pathlib import Path

CONTENT_ROOT = Path(__file__).resolve().parents[2]
OUTER_VAULT = CONTENT_ROOT.parent


def build_files(system: str, ext_sources: str, ext_pictures: str) -> dict[Path, str]:
    sdir = CONTENT_ROOT / system
    sm = sdir / "Study Material"

    hub = f"""---
title: {system} Hub
type: system-hub
system: {system}
status: active
cssclasses:
  - study-guide
---

# {system}

> [!info] Module setup
> Scaffolded with the lean 5-layer blueprint ([[Other/Next-Block Blueprint|Next-Block Blueprint]]). Update assessment dates, lecture schedule, and exam-scope cues once the syllabus arrives.

## Start here

- **Active exam prep:** [[{system}/Study Material/Study Guide/Quiz 1 Study Map|Quiz 1 Study Map]] · [[{system}/Study Material/Study Guide/Final Study Map|Final Study Map]]
- **Fast daily review:** [[{system}/Study Material/Study Guide/Lectures in One Minute|Lectures in One Minute]] · [[{system}/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- **Side-by-side comparators:** [[{system}/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]] · [[{system}/Study Material/Conditions/Conditions Quick HY Review|Conditions Quick HY Review]] · [[{system}/Study Material/Drugs/Drug Comparator|Drug Comparator]]
- **Organisms & mnemonics:** [[{system}/Study Material/Organisms|Organisms]] · [[{system}/Study Material/Mnemonics|Mnemonics]]
- **Live lecture index:** [[{system}/Lecture/Lecture Index|Lecture Index]] · [[Other/Bases/Vault Lectures.base|Vault Lectures Base]]

## Assessments

| Assessment | Date | Weight | Scope / Map |
|---|---|---:|---|
| **Quiz 1** | TBD | TBD | [[{system}/Study Material/Study Guide/Quiz 1 Study Map\\|Quiz 1 Study Map]] |
| **Final exam** | TBD | TBD | [[{system}/Study Material/Study Guide/Final Study Map\\|Final Study Map]] |

## Per-exam-unit Integration checkpoints

Build integration pathways **at the end of each exam unit** (never wait until finals week):

- [ ] **Quiz 1 unit:** *(list 2–4 cross-lecture reasoning pathways once Week 1–2 lectures arrive)*
- [ ] **Final / late-block unit:** *(list 2–4 late-block pathways — required before `complete-system` passes)*

## Source locations (external & read-only)

| Role | Location |
|---|---|
| **Lecture sources (RLS, Slides, Transcripts)** | `{ext_sources}` |
| **Pictures & Slide Exports (originals)** | `{ext_pictures}` |
| **Vault media (WebP q85 ≤1,800 px)** | `{system}/Other/Media/<ID>/` |
| **Manifests & validation** | `{system}/Other/Production/` |
"""

    lecture_index = f"""---
title: Lecture Index
type: lecture-index
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Lecture Index"
---

# Lecture Index

Each lecture has one canonical flat detailed note in `{system}/Lecture/` (target ≤3,500 words, bold ≤15–20%). Source files remain external and read-only.

## Live View (Obsidian Base)

![[Other/Bases/Vault Lectures.base#All Lectures by System]]

## Lecture Log

| ID | Lecture | Exam Unit | Canonical Note | Source Status |
|---|---|---|---|---|
"""

    one_min = f"""---
title: Lectures in One Minute
type: study-guide
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Lectures in One Minute"
---

# Lectures in One Minute

> [!info] Budget rule
> Strictly **3–5 bullets (≤100 words) per lecture** so the entire block stays readable in ~15 minutes.
"""

    emphasized = f"""---
title: Emphasized Exam Content
type: study-guide
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Emphasized Exam Content"
---

# Emphasized Exam Content

Explicit lecturer exam cues, repeated stress points, and confirmed "not tested" boundaries captured from transcripts and slide notes.
"""

    quiz1_map = f"""---
title: Quiz 1 Study Map
type: study-map
system: {system}
status: active
exam_unit: Quiz 1
cssclasses:
  - study-guide
aliases:
  - "{system} - Quiz 1 Study Map"
---

# Quiz 1 Study Map

> [!info] Assessment scope
> Date: TBD · Weight: TBD · Covers lectures tagged `exam_unit: Quiz 1`.

## In-Scope Lectures

![[Other/Bases/Vault Lectures.base#By Exam Unit]]

## Must-Know Comparators & Integration Pathways

- 

## Explicitly Out of Scope

- 
"""

    final_map = f"""---
title: Final Study Map
type: study-map
system: {system}
status: active
exam_unit: Final
cssclasses:
  - study-guide
aliases:
  - "{system} - Final Study Map"
---

# Final Study Map

> [!info] Assessment scope
> Date: TBD · Weight: TBD · Cumulative — highlight late-block heavy topics here.

## High-Yield Priorities

- [[{system}/Study Material/Study Guide/Emphasized Exam Content|Emphasized Exam Content]]
- [[{system}/Study Material/Conditions/Comparator/Condition Comparators|Condition Comparators]]
- [[{system}/Study Material/Drugs/Drug Comparator|Drug Comparator]]
"""

    drug_comp = f"""---
title: Drug Comparator
type: comparator
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Drug Comparator"
---

# Drug Comparator

> [!info] Pharmacology completeness rule
> Every lecture teaching pharmacology MUST route its drug classes here (class-level tables first; avoid near-identical per-drug clone notes).

| Class | Prototypes | Mechanism / Target | Primary Clinical Uses | Signature Adverse Effects / Contraindications | Source |
|---|---|---|---|---|---|
"""

    cond_comp = f"""---
title: Condition Comparators
type: condition-comparator
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Condition Comparators"
---

# Condition Comparators

> [!info] Scope
> Core and Comparator conditions only (incidental mentions excluded; synonyms merged to one canonical heading). Link organ-grouped comparator sheets below.

## Organ / Topic Comparator Sheets

- *(Add links to `{system}/Study Material/Conditions/Comparator/<Organ/Subtopic> Disorders.md` as lectures are processed)*
"""

    cond_hy = f"""---
title: Conditions Quick HY Review
type: conditions-quick-hy
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Conditions Quick HY Review"
---

# Conditions Quick HY Review

High-yield 3-line discriminator cards for **Core** and **Comparator** conditions only.
"""

    organisms = f"""---
title: Organism Review
type: organism-index
system: {system}
status: active
cssclasses:
  - study-guide
aliases:
  - "{system} - Organisms Mentioned"
  - "{system} - Organism Review"
---

# Organism Review

Pathogens and clinically relevant organisms explicitly discussed in {system} lectures.
"""

    mnemonics = f"""---
title: Mnemonics
type: mnemonics
system: {system}
status: complete
cssclasses:
  - study-guide
aliases:
  - "{system} - Mnemonics"
---

# Mnemonics

Source-tagged mnemonics for {system}.
"""

    integ_json = json.dumps(
        {
            "schema_version": 2,
            "system": system,
            "exam_units_checked": [],
            "candidates": [],
            "waived": [],
            "unresolved": [],
            "built_notes": [],
            "validated": False,
        },
        indent=2,
    ) + "\n"

    return {
        sdir / f"{system} Hub.md": hub,
        sdir / "Lecture" / "Lecture Index.md": lecture_index,
        sm / "Study Guide" / "Lectures in One Minute.md": one_min,
        sm / "Study Guide" / "Emphasized Exam Content.md": emphasized,
        sm / "Study Guide" / "Quiz 1 Study Map.md": quiz1_map,
        sm / "Study Material": None,  # unused placeholder
        sm / "Study Guide" / "Final Study Map.md": final_map,
        sm / "Drugs" / "Drug Comparator.md": drug_comp,
        sm / "Conditions" / "Comparator" / "Condition Comparators.md": cond_comp,
        sm / "Conditions" / "Conditions Quick HY Review.md": cond_hy,
        sm / "Organisms.md": organisms,
        sm / "Mnemonics.md": mnemonics,
        sdir / "Other" / "Production" / "integration-resolution.json": integ_json,
    }


def update_bookmarks(system: str, dry_run: bool) -> None:
    bm_path = OUTER_VAULT / ".obsidian" / "bookmarks.json"
    data = json.loads(bm_path.read_text(encoding="utf-8"))
    new_group = {
        "type": "group",
        "ctime": 1796500000000,
        "title": f"{system} — Active Study",
        "items": [
            {"type": "file", "ctime": 1796500000001, "path": f"Systems Vault/{system}/{system} Hub.md", "title": f"{system} Hub"},
            {"type": "file", "ctime": 1796500000002, "path": f"Systems Vault/{system}/Study Material/Study Guide/Quiz 1 Study Map.md", "title": f"{system} Quiz 1 Study Map"},
            {"type": "file", "ctime": 1796500000003, "path": f"Systems Vault/{system}/Study Material/Study Guide/Lectures in One Minute.md", "title": "Lectures in One Minute"},
            {"type": "file", "ctime": 1796500000004, "path": f"Systems Vault/{system}/Study Material/Conditions/Comparator/Condition Comparators.md", "title": "Condition Comparators"},
            {"type": "file", "ctime": 1796500000005, "path": f"Systems Vault/{system}/Study Material/Drugs/Drug Comparator.md", "title": "Drug Comparator"},
        ],
    }
    # Keep every other bookmark; replace only a same-named group, placed after Vault Control & Bases
    items = [it for it in data.get("items", []) if it.get("title") != new_group["title"]]
    pos = next((i + 1 for i, it in enumerate(items) if it.get("title") == "Vault Control & Bases"), 0)
    items.insert(pos, new_group)
    data["items"] = items
    if dry_run:
        print(f"[DRY RUN] Would update {bm_path} with '{system} — Active Study' bookmark group.")
    else:
        bm_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Updated {bm_path} with '{system} — Active Study' bookmark group.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a new medical block in Systems Vault.")
    parser.add_argument("system", help="Exact block/system folder name (e.g., GI, Neuro, Heme)")
    parser.add_argument("--external-sources", default=None, help="External read-only lecture source path")
    parser.add_argument("--external-pictures", default=None, help="External read-only pictures path")
    parser.add_argument("--update-bookmarks", action="store_true", help="Rotate Obsidian bookmarks to this new block")
    parser.add_argument("--dry-run", action="store_true", help="Preview folders/files without writing")
    args = parser.parse_args()

    system = args.system.strip()
    if not system or any(ch in system for ch in "/\\<>:"):
        print("Error: pass an actual block name (e.g., GI, Neuro) without slashes or placeholder brackets.", file=sys.stderr)
        return 1

    ext_sources = args.external_sources or str(Path.home() / "Desktop" / system / "Lectures")
    ext_pictures = args.external_pictures or str(Path.home() / "Desktop" / f"{system} Pictures")

    sdir = CONTENT_ROOT / system
    extra_dirs = [
        sdir / "Lecture",
        sdir / "Study Material" / "Study Guide",
        sdir / "Study Material" / "Conditions" / "Comparator",
        sdir / "Study Material" / "Drugs",
        sdir / "Study Material" / "Concepts",
        sdir / "Study Material" / "Integration",
        sdir / "Other" / "Media",
        sdir / "Other" / "Production",
    ]

    files = {k: v for k, v in build_files(system, ext_sources, ext_pictures).items() if v is not None}

    if args.dry_run:
        print(f"[DRY RUN] Would create {len(extra_dirs)} directories and {len(files)} starter files under {sdir}:")
        for p in sorted(files):
            status = "EXISTS (skip)" if p.exists() else "CREATE"
            print(f"  [{status}] {p.relative_to(CONTENT_ROOT)}")
    else:
        for d in extra_dirs:
            d.mkdir(parents=True, exist_ok=True)
        created = 0
        skipped = 0
        for p, content in sorted(files.items()):
            if p.exists():
                skipped += 1
                print(f"  [SKIP existing] {p.relative_to(CONTENT_ROOT)}")
            else:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
                created += 1
                print(f"  [CREATED] {p.relative_to(CONTENT_ROOT)}")
        print(f"Scaffold complete for '{system}': {created} files created, {skipped} skipped.")

    if args.update_bookmarks:
        update_bookmarks(system, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
