#!/usr/bin/env python3
"""Generate the repository landing page (README.md) and banner SVG from live vault counts.

Run from anywhere:  python3 Other/Publishing/build_readme.py
Writes: README.md, Other/Publishing/assets/banner.svg
Requires: the .browse/ tree from build_github_docs.py for the "browse" links.
"""
import glob
import os
from urllib.parse import quote

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ASSETS = os.path.join(ROOT, "Other", "Publishing", "assets")

SYSTEMS = [
    # name, icon, accent, scope text
    ("Cardiovascular", "❤️", "e11d48", "Excitation–contraction coupling, ECG, hemodynamics, microcirculation, baroreflexes, imaging"),
    ("Pulmonary", "🫁", "0ea5e9", "Mechanics, spirometry, gas exchange, chest imaging, sleep, obstructive and restrictive disease"),
    ("Renal", "🧪", "f59e0b", "Filtration and tubular transport, fluid and acid–base, diuretics, glomerular and tubulointerstitial disease"),
    ("Repro", "🌸", "ec4899", "HPG physiology, menstrual cycle, pregnancy, GYN/GU/placental and breast pathology"),
    ("Endo", "🦋", "14b8a6", "Hypothalamic–pituitary axis, thyroid, calcium, adrenal, diabetes, energy balance"),
    ("Heme-Onc", "🩸", "dc2626", "Anemia, hemostasis and thrombosis, transfusion, hematologic and solid-tumor malignancy"),
    ("Neuro-Psych", "🧠", "8b5cf6", "Neuroanatomy and localization, stroke, CNS infection, receptor pharmacology, psychiatry"),
    ("Immunology", "🛡️", "22c55e", "Host defense, adaptive immunity, immunodeficiency, hypersensitivity, autoimmunity, transplantation"),
    ("Microbiology", "🦠", "6366f1", "Bacteria, antimicrobials, fungi, parasites, viruses, antivirals, STIs"),
]


def count(pattern):
    return len(glob.glob(os.path.join(ROOT, pattern), recursive=True))


def stats(system):
    lect = count(f"{system}/Other/Production/*/lecture-manifest.json")
    notes = count(f"{system}/Lecture/*Detailed Notes.md")
    imgs = count(f"{system}/**/*.webp")
    comp = count(f"{system}/Study Material/Conditions/Comparator/*.md")
    integ = sum(
        1 for p in glob.glob(os.path.join(ROOT, f"{system}/Study Material/Integration/*.md"))
        if not os.path.basename(p).endswith("Index.md")
    )
    drugs = count(f"{system}/Study Material/Drugs/*.md")
    return dict(lectures=lect, notes=notes, images=imgs, comparators=comp, integration=integ, drugs=drugs)


def link(*parts):
    p = "/".join(parts)
    return quote(p, safe="/-._~")


def first_existing(*cands):
    for c in cands:
        if os.path.exists(os.path.join(ROOT, c)):
            return c
    return None


def banner(total_lect, total_sys, total_notes, total_imgs):
    colors = [s[2] for s in SYSTEMS]
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1) * 100:.0f}%" stop-color="#{c}"/>' for i, c in enumerate(colors)
    )
    chips = ""
    x = 80
    for name, icon, color, _ in SYSTEMS:
        w = 24 + len(name) * 11
        chips += (
            f'<g transform="translate({x},238)"><rect width="{w}" height="34" rx="17" fill="#ffffff" fill-opacity="0.16"/>'
            f'<text x="{w/2}" y="22" text-anchor="middle" font-size="15" font-weight="600" fill="#ffffff">{name}</text></g>'
        )
        x += w + 10
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" role="img" aria-label="Systems Vault">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1e1b4b"/><stop offset="55%" stop-color="#312e81"/><stop offset="100%" stop-color="#0f172a"/></linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient>
  </defs>
  <rect width="1280" height="320" rx="20" fill="url(#bg)"/>
  <rect x="0" y="300" width="1280" height="20" fill="url(#bar)"/>
  <circle cx="1130" cy="70" r="150" fill="#6366f1" fill-opacity="0.15"/>
  <circle cx="1210" cy="190" r="90" fill="#14b8a6" fill-opacity="0.12"/>
  <g font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" fill="#ffffff">
    <text x="80" y="118" font-size="64" font-weight="800" letter-spacing="-1">Systems Vault</text>
    <text x="80" y="164" font-size="25" fill="#c7d2fe">An exam-first, source-faithful medical school study system</text>
    <text x="80" y="204" font-size="19" fill="#a5b4fc">{total_sys} systems  ·  {total_lect} lectures  ·  {total_notes:,} study notes  ·  {total_imgs:,} figures</text>
    {chips}
  </g>
</svg>
'''


def media_ignored():
    try:
        txt = open(os.path.join(ROOT, ".gitignore"), encoding="utf-8").read().splitlines()
    except OSError:
        return True
    return any(l.strip() in ("*.webp", "**/Media/") for l in txt)


MEDIA_IGNORED_TEXT = (
    "A curated set of figures from hubs, comprehensive guides, rapid-review surfaces, and comparators is included for private collaboration. "
    "The remaining image libraries stay outside Git because they are large and may have separate usage restrictions. "
    "The GitHub-readable copy labels omitted figures instead of linking to missing files. Do not add the full media library to ordinary Git history without a deliberate Git LFS migration."
)
MEDIA_TRACKED_TEXT = (
    "WebP figures are tracked in Git (already compressed, roughly 360 MB in total), so a clone shows every embedded figure, including the GitHub-readable `.browse/` copy. "
    "Original PDFs, PNG/JPG exports and slide decks stay out of Git."
)


def tracked_webp():
    import subprocess
    try:
        out = subprocess.run(["git", "-C", ROOT, "ls-files", "*.webp"], capture_output=True, text=True, check=True).stdout
        return len([l for l in out.splitlines() if l.strip()])
    except Exception:
        return 0


def media_text(total_on_disk):
    n = tracked_webp()
    allowlist_path = os.path.join(ROOT, "Other", "Publishing", "media-allowlist.txt")
    allowlist_n = 0
    if os.path.exists(allowlist_path):
        with open(allowlist_path, encoding="utf-8") as f:
            allowlist_n = sum(1 for l in f if l.strip() and not l.startswith("#"))
    if not media_ignored() or (allowlist_n > 0 and n >= allowlist_n):
        return (
            f"All embedded WebP figures ({n:,} compressed images) are tracked in Git so a private clone and the GitHub-readable `.browse/` copy render every figure. "
            "Original PDFs, PNG/JPG exports, slide decks, and unreferenced media remain outside Git."
        )
    if n > 100:
        return (
            f"A curated subset of figures ({n:,} of about {total_on_disk:,} WebP images) is tracked in Git so key diagrams and mnemonics render on a clone. "
            "The remaining image libraries stay outside Git because they are large and may have separate usage restrictions, so some embedded figures will not display. "
            "The GitHub-readable `.browse/` copy shows a \"figure not included\" placeholder in their place."
        )
    return MEDIA_IGNORED_TEXT


def main():
    os.makedirs(ASSETS, exist_ok=True)
    rows, tl, tn, ti = [], 0, 0, 0
    cards = []
    for name, icon, color, scope in SYSTEMS:
        s = stats(name)
        tl += s["lectures"]
        tn += s["notes"]
        ti += s["images"]
        hub = first_existing(f".browse/{name}/{name} Hub.markdown")
        guide = first_existing(f".browse/{name}/Study Material/Study Guide/{name} - Comprehensive Study Guide.markdown")
        idx = first_existing(f".browse/{name}/Lecture/{name} - Lecture Index.markdown")
        cells = []
        for label, p in (("Hub", hub), ("Study Guide", guide), ("Lectures", idx)):
            cells.append(f"[{label}]({link(p)})" if p else "—")
        lec_cell = str(s["lectures"])
        rows.append(
            f"| {icon} **{name}** | {scope} | {lec_cell} | {s['comparators']} | {s['integration']} | " + " · ".join(cells) + " |"
        )
    # total notes = all public notes across systems
    total_notes = sum(1 for n, *_ in SYSTEMS for f in glob.glob(os.path.join(ROOT, n, "**", "*.md"), recursive=True) if "/Production/" not in f)
    open(os.path.join(ASSETS, "banner.svg"), "w", encoding="utf-8").write(banner(tl, len(SYSTEMS), total_notes, ti))

    md = f'''<!-- Generated by Other/Publishing/build_readme.py — edit that script (or its tagline table), not this file. -->
<p align="center">
  <img src="Other/Publishing/assets/banner.svg" alt="Systems Vault — exam-first medical school study system" width="100%">
</p>

<p align="center">
  <img alt="lectures" src="https://img.shields.io/badge/lectures-{tl}-6366f1?style=for-the-badge">
  <img alt="systems" src="https://img.shields.io/badge/systems-{len(SYSTEMS)}-0ea5e9?style=for-the-badge">
  <img alt="notes" src="https://img.shields.io/badge/study%20notes-{total_notes:,}-14b8a6?style=for-the-badge">
  <img alt="figures" src="https://img.shields.io/badge/figures-{ti:,}-f59e0b?style=for-the-badge">
  <img alt="Obsidian" src="https://img.shields.io/badge/made%20with-Obsidian-7c3aed?style=for-the-badge&logo=obsidian&logoColor=white">
</p>

<h3 align="center">Every lecture distilled, compared, connected, and ready for the exam.</h3>

<p align="center">
  <a href=".browse/index.md"><b>📖 Browse online</b></a> ·
  <a href="#-explore-by-system"><b>🧭 Systems</b></a> ·
  <a href="#-how-it-works"><b>⚙️ How it works</b></a> ·
  <a href="SOURCES.md"><b>🙏 Sources &amp; credits</b></a>
</p>

---

## 🧭 Explore by system

| System | Covers | Lectures | Comparators | Integration notes | Start here |
|---|---|---:|---:|---:|---|
{chr(10).join(rows)}

> [!TIP]
> New here? Open a system's **Study Guide** first for the topic-organized review, then use the **Lecture** notes for the source-faithful detail.

## ⚙️ How it works

Every lecture flows through the same five layers, so review stays dense instead of duplicated:

```mermaid
flowchart LR
    A["📄 Canonical lecture note<br/>source-faithful, exam-cued"] --> B["⚡ Lectures in One Minute<br/>3–5 bullets each"]
    A --> C["⚖️ Side-by-side comparators<br/>conditions · drugs"]
    A --> D["🔗 Integration pathways<br/>cross-lecture reasoning"]
    B --> E["📚 Comprehensive Study Guide<br/>deduplicated, by topic"]
    C --> E
    D --> E
    style A fill:#eef2ff,stroke:#6366f1,color:#1e1b4b
    style E fill:#ecfdf5,stroke:#14b8a6,color:#064e3b
```

| Layer | What you get |
|---|---|
| **Lecture notes** | One note per lecture, with a one-minute summary, exam and board cues, and tables for fast comparison |
| **Exam maps** | Lectures in One Minute, Emphasized Exam Content, and per-exam study maps built from the lecturers' own emphasis cues |
| **Comparators** | Condition and drug side-by-sides, plus quick high-yield reviews |
| **Integration** | Curated pathways that connect physiology, pathology, pharmacology and diagnostics across lectures |
| **Study guide** | A single deduplicated, topic-organized review per system |

## 🖥️ Start here

1. **In Obsidian (best):** clone the repository, open the cloned folder itself as a vault, and enable the bundled `study-guide` CSS snippet if Obsidian does not enable it automatically. You get live Bases dashboards, the graph view and the full study-guide styling. Begin with the [Medical School Dashboard](Medical%20School%20Dashboard.md) or a system hub above.
2. **On GitHub:** the [`.browse/`](.browse/index.md) folder is a GitHub-friendly render of the whole vault (links, callouts and available figures converted).
3. **As a website:** use the local MkDocs build or manual build-only workflow in [`Other/Publishing/`](Other/Publishing/). Public deployment is not enabled by default.

The repository includes portable Obsidian settings for automatic link updates, full-width reading, typed properties and responsive study-guide layouts. Workspace state and third-party plugins are intentionally excluded.

## 🎯 Choose a study route

- **First pass through a system:** open its Hub, skim the Comprehensive Study Guide, then use **Lectures in One Minute** to spot topics that need a closer read.
- **Exam-focused review:** start with **Emphasized Exam Content** and the relevant exam map, retrieve the key distinctions from memory, then revisit the matching lecture notes.
- **Reasoning practice:** work an **Integration** pathway, check a condition or drug comparator when two choices feel similar, and return to the lecture note for detail.

## 🗂️ Repository layout

```text
<repo root>/
├── <System>/                 # one per system (Cardiovascular … Microbiology)
│   ├── <System> Hub.md       # entry point
│   ├── Lecture/              # canonical lecture notes + Lecture Index
│   ├── Study Material/       # Study Guide · Conditions · Drugs · Integration
│   └── Other/                # media, manifests, reference layers
├── Medical School Dashboard.md
├── Other/                    # templates, Bases, blueprint, publishing tools
└── .browse/                  # generated GitHub-readable copy (do not edit)
```

## 🔒 Repository boundaries

> [!IMPORTANT]
> This is a **private educational workspace**. It is not medical advice, does not replace the original course materials, and is **not licensed for public redistribution**.

This Git repository contains the Markdown knowledge base, production metadata, live Obsidian Bases, and a minimal portable visual configuration. It intentionally excludes professor source PDFs, installed plugins and workspace state.

Some production manifests retain **machine-local source paths** for provenance and local rebuilds. They are not required to read the notes and will not resolve on another computer. They are acceptable only while this repository remains private and limited to trusted collaborators.

__MEDIA__

## 🤝 Collaboration

- Keep the repository **private**; invite only collaborators authorized to view the underlying course-derived work.
- Open pull requests for broad structural changes.
- Pull requests that change Markdown or publishing inputs run publishing tests and verify generated `README.md`, `.browse/`, and media-allowlist outputs are current.
- Do not commit source PDFs, credentials, installed plugins or personal workspace state.
- Run the vault verifier and `git diff --check` before merging.

The workflow contract is in [AGENTS.md](AGENTS.md); the architecture is in [Other/Next-Block Blueprint.md](Other/Next-Block%20Blueprint.md).

## 🙏 Sources and credits

Built for personal, non-commercial study from course lectures, slide decks and transcripts, supplemented with visual mnemonics from Sketchy. All credit for the underlying teaching content and artwork belongs to the original lecturers and publishers; see [SOURCES.md](SOURCES.md) for the full attribution. These notes are study aids, not medical advice.

Attribution does not by itself authorize public redistribution of copyrighted material.

<sub>Refresh this page: <code>python3 Other/Publishing/build_github_docs.py --clean &amp;&amp; python3 Other/Publishing/build_readme.py</code></sub>
'''
    md = md.replace("__MEDIA__", media_text(ti))
    open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8").write(md)
    print({"lectures": tl, "notes": total_notes, "images": ti})


if __name__ == "__main__":
    main()
