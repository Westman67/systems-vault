---
title: "START HERE - Obsidian and AI Guide"
type: guide
status: active
cssclasses:
  - study-guide
---

# START HERE: Systems Vault Setup and Access Guide

Welcome to **Systems Vault**, an Obsidian medical school study knowledge base covering **9 organ systems, 339 lectures, 1,346 study notes, and 4,586 figures**.

This guide has two complete walkthroughs:

1. **Human Walkthrough** — how to download the vault from Google Drive, install Obsidian, open the vault properly, and navigate every study layer.
2. **AI Walkthrough** — how to connect AI tools to these notes, plus a direct reference section for AI agents reading this vault.

> [!NOTE]
> These notes are personal educational study aids built from course lectures and study materials. They are not medical advice and do not replace primary course materials or clinical references.

---

## Part 1: Human Walkthrough (Download, Obsidian Setup, and Studying)

### Step 1: Download the Vault from Google Drive

Obsidian reads plain Markdown (`.md`) files directly from a local folder on your device. You cannot open a vault directly inside the Google Drive website or inside an unextracted `.zip` file.

1. In Google Drive, right-click the **`systems vault`** folder and select **Download**.
   - Google Drive will zip the folder (434.55 MiB across 6,644 files) and save it to your `Downloads` folder.
2. **Unzip** the downloaded archive:
   - **macOS:** double-click the `.zip` file.
   - **Windows:** right-click the `.zip` file, choose **Extract All...**, and extract it completely.
3. **Move the unzipped folder** to a permanent location (for example `Documents/Systems Vault` or `Desktop/Systems Vault`) so it is not accidentally cleared from `Downloads`.
4. **Check that the `.obsidian` settings folder is present** inside the unzipped `systems vault` folder:
   - **macOS:** open the folder in Finder and press `Cmd + Shift + .` to toggle hidden files.
   - **Windows:** open File Explorer, click **View -> Show -> Hidden items**.
   - If Google Drive's web download skipped the hidden `.obsidian` folder, the notes and images will still work normally in Obsidian, and you can either download the `.obsidian` folder separately from Drive or use Google Drive for Desktop / `rclone` to preserve hidden folders automatically.

> [!TIP]
> **Using Google Drive for Desktop (optional alternative):** If you have Google Drive for Desktop installed, you can copy `systems vault` from your mounted Drive folder to a local folder on your computer. Avoid editing an active Obsidian vault directly inside a cloud-only "streamed" Drive folder, because Obsidian needs local copies of files and simultaneous cloud sync can create duplicate conflict files.

---

### Step 2: Download and Install Obsidian

Obsidian is free for personal use and works offline on macOS, Windows, Linux, iOS, and Android.

1. Go to [https://obsidian.md/download](https://obsidian.md/download).
2. Download the installer for your operating system (use the latest version so built-in **Obsidian Bases** work properly).
3. Install and open Obsidian:
   - **macOS:** open the `.dmg` file and drag **Obsidian** into **Applications**.
   - **Windows:** run the `.exe` installer.

---

### Step 3: Open Systems Vault in Obsidian

1. On the Obsidian welcome screen, next to **Open folder as vault**, click **Open**.
   - If you already use Obsidian, click the **vault switcher icon** (bottom-left corner of the sidebar) -> **Manage vaults...** -> **Open folder as vault**.
2. Select the **`systems vault`** root folder itself — the folder that directly contains `Medical School Dashboard.md`, `Cardiovascular/`, `Pulmonary/`, `Renal/`, etc.
   - **Important:** Do **not** open an individual system folder (like `Cardiovascular`) as its own vault, and do **not** open a parent folder above `systems vault`. Opening the exact root folder ensures every `[[wikilink]]`, embedded figure, dashboard, and Base works properly.
3. If Obsidian asks whether to trust the vault configuration, click **Trust author and enable plugins** (or **Continue**). This vault uses **only built-in Obsidian core plugins** — no third-party community plugins are required.

---

### Step 4: Verify Visual Settings (Takes 30 Seconds)

The vault includes a pre-configured `.obsidian/` folder with styling and core plugin settings. Confirm these two settings in Obsidian (**Settings** gear icon in the bottom-left corner):

1. **Study-guide CSS snippet (recommended):**
   - Go to **Settings -> Appearance -> CSS snippets**.
   - Confirm **`study-guide`** is toggled **ON**. (If it does not appear, click the refresh arrows next to CSS snippets; if `.obsidian/snippets/study-guide.css` was missing from your download, download `.obsidian` from Google Drive and place it in the vault root.)
   - This snippet enables full-width reading, color-coded callouts, clean tables, and responsive two-column figure layouts.
2. **Core plugins:**
   - Go to **Settings -> Core plugins**.
   - Confirm **Bases**, **Backlinks**, **Graph view**, **Outline**, **Properties view**, and **Quick switcher** are toggled **ON**.
3. **Theme:**
   - Light mode (**Settings -> Appearance -> Base color scheme -> Light**) is recommended for clearest readability of tables and embedded medical figures, though Dark mode also works.

---

### Step 5: How to Access and Navigate the Notes

#### Best Starting Points

| Note | Purpose |
|---|---|
| `[[Medical School Dashboard]]` | Master overview of all 9 systems, quick links to every Hub, and vault tracking |
| `[[Cardiovascular Hub]]` (and each `<System> Hub`) | Entry point for one organ system with links to its study guide, lectures, comparators, and integration notes |
| `Other/Bases/Vault Lectures.base` | Live, filterable database table of all lectures across systems |
| `Other/Bases/Study Material Tracker.base` | Live overview of study material artifacts across systems |

#### Systems Included (9 Systems, 339 Lectures)

| System | Folder | Lectures |
|---|---|---:|
| Cardiovascular | `Cardiovascular/` | 45 |
| Pulmonary | `Pulmonary/` | 39 |
| Renal | `Renal/` | 41 |
| Reproductive | `Repro/` | 36 |
| Endocrine | `Endo/` | 47 |
| Hematology-Oncology | `Heme-Onc/` | 26 |
| Neurology-Psychiatry | `Neuro-Psych/` | 43 |
| Immunology | `Immunology/` | 24 |
| Microbiology | `Microbiology/` | 38 |

#### Folder Layout Inside Every System

```text
<System>/
├── <System> Hub.md                         # Main starting page for the system
├── Lecture/
│   ├── Lecture Index.md                    # Master list of every lecture in the block
│   └── <ID> <Title> - Detailed Notes.md    # Source-faithful canonical lecture notes
├── Study Material/
│   ├── Concepts.md                         # Concept library / consolidated concepts (or Concepts/ folder in Cardio & Pulmonary)
│   ├── Mnemonics.md                        # Tagged mnemonics (First Aid, GuruPrep, FA CPR/Cases)
│   ├── Organisms.md                        # Organism review for the system
│   ├── Study Guide/
│   │   ├── Comprehensive Study Guide.md    # Full deduplicated topic review
│   │   ├── Lectures in One Minute.md       # Ultra-fast 3–5 bullet lecture summaries
│   │   └── Emphasized Exam Content.md      # High-yield exam cues & study maps
│   ├── Conditions/                         # Quick HY review & side-by-side condition comparators
│   ├── Drugs/                              # Drug comparator & class/drug notes
│   ├── Integration/                        # Cross-lecture mechanism & reasoning pathways
│   └── Topics/                             # Subject-organized topic reviews (earlier five blocks)
└── Other/
    └── Media/                              # Embedded WebP diagrams and figures
```

#### Essential Obsidian Shortcuts

| Action | macOS | Windows / Linux |
|---|---|---|
| Quick Switcher (jump to any note by name) | `Cmd + O` | `Ctrl + O` |
| Search across all notes | `Cmd + Shift + F` | `Ctrl + Shift + F` |
| Search inside current note | `Cmd + F` | `Ctrl + F` |
| Toggle Reading vs Editing view | `Cmd + E` | `Ctrl + E` |
| Open Graph View | `Cmd + G` | `Ctrl + G` |
| Navigate Back / Forward | `Cmd + Opt + Left/Right` | `Ctrl + Alt + Left/Right` |
| Command Palette | `Cmd + P` | `Ctrl + P` |

#### Recommended Study Workflows

1. **First pass on a system:** Open `<System> Hub` -> read `Comprehensive Study Guide` -> skim `Lectures in One Minute` to spot weak areas -> open the specific lecture note in `Lecture/` for deeper detail.
2. **Exam cram / rapid review:** Start with `Emphasized Exam Content` and `Lectures in One Minute`, then drill side-by-side distinctions in `Study Material/Conditions/` and `Study Material/Drugs/`.
3. **Clinical reasoning and board prep:** Work through `Study Material/Integration/` to connect physiology, pathology, diagnostics, and pharmacology across lectures.

#### Accessing on iPhone, iPad, or Android (Optional)

- **Apple devices (free with iCloud):** Install Obsidian on iOS/iPadOS, create a vault stored in iCloud Drive, and copy the contents of `systems vault` into that iCloud Obsidian folder from a Mac (or via the Files app).
- **Cross-platform:** Use Obsidian Sync (paid) or copy the unzipped folder into local device storage on Android and open it via **Open folder as vault** in the Obsidian mobile app.

---

## Part 2: AI Walkthrough (Using Systems Vault with AI Tools)

Because every note in Systems Vault is plain Markdown (`.md`) with clean YAML frontmatter and structured folders, AI tools can read, search, quiz, and synthesize directly from the vault with high accuracy.

### Option A: Local AI Assistants & Coding Agents (Best Full-Vault Experience)

Tools that can read local folders directly — such as **Claude Code**, **Codex**, **Antigravity**, **Cursor**, **Windsurf**, **Gemini CLI**, or **OpenCode** — can work across all 339 lectures at once without manual file uploads.

1. Download and unzip `systems vault` to a local folder (Part 1, Step 1).
2. Open that folder as your project/workspace in your AI tool.
3. Point the AI to this guide or `AGENTS.md` / `CLAUDE.md` if you want it to understand the vault conventions.
4. Ask targeted questions, request quizzes, or ask for cross-system comparisons grounded strictly in the vault files.

### Option B: Web Chat AIs (ChatGPT, Claude, Gemini, NotebookLM)

Web chat tools cannot browse all 6,644 files at once, so upload the highest-leverage files for the system or topic you are studying:

- **For a full-system tutor or NotebookLM notebook:** upload these 4–5 files from one system folder:
  1. `<System>/Study Material/Study Guide/Comprehensive Study Guide.md`
  2. `<System>/Study Material/Study Guide/Lectures in One Minute.md`
  3. `<System>/Study Material/Conditions/` (such as `Conditions Quick HY Review.md` and comparator sheets)
  4. `<System>/Study Material/Drugs/` (such as `Drug Comparator.md`)
  5. Any relevant files from `<System>/Study Material/Integration/`
- **For a single-lecture deep dive:** upload the specific `<System>/Lecture/<ID> <Title> - Detailed Notes.md` file (and optionally any `.webp` figures from `<System>/Other/Media/<ID>/` if you want image-based questioning).

> [!TIP]
> If a web tool rejects `.md` uploads (some versions of NotebookLM or mobile pickers prefer `.txt`), simply rename a copy from `.md` to `.txt` — the Markdown text inside works identically.

### Option C: Local Search / MCP Integrations

If you use an Obsidian MCP server, **Miyo**, or a local RAG tool, point the indexer at the local `systems vault` folder and exclude `.obsidian/` if you only want note content indexed.

### Starter Prompts You Can Copy and Paste

- **Source-faithful quizzing:**
  > Using only the files in `Cardiovascular/`, write 10 USMLE-style clinical vignettes testing high-yield distinctions from `Study Guide/Emphasized Exam Content.md` and `Drugs/Drug Comparator.md`. Wait for my answer after each question, then explain why the right answer is correct and why each distractor is wrong, citing the exact note title.
- **Cross-system comparison:**
  > Search `Renal/` and `Cardiovascular/` and build a side-by-side table comparing every diuretic class mentioned across both systems, including site of action, electrolyte effects, acid-base changes, and clinical indications. Cite the exact lecture notes used.
- **Weak-spot explanation:**
  > Read `Pulmonary/Lecture/` notes covering ventilation-perfusion matching and hypoxemia. Walk me through the mechanism step by step using only what is in the vault, and flag any question I should double-check against primary textbooks.

---

## Part 3: Direct Reference for AI Agents Reading This Vault

If you are an AI agent operating inside this `systems vault` directory, follow this navigation protocol to answer user requests accurately and efficiently:

### 1. Directory and File Discovery Order

1. **Locate the system and lecture first** using:
   - `Medical School Dashboard.md`
   - `<System>/<System> Hub.md`
   - `<System>/Lecture/Lecture Index.md`
   - `Other/Bases/Vault Lectures.base` (YAML-based Obsidian Bases config; query the underlying YAML frontmatter in `<System>/Lecture/*.md`)
2. **Choose the right layer for the user's question:**
   - **Broad overview / topic synthesis:** `<System>/Study Material/Study Guide/Comprehensive Study Guide.md`
   - **Fast review / high-yield cues:** `<System>/Study Material/Study Guide/Lectures in One Minute.md` and `Emphasized Exam Content.md`
   - **Differential / side-by-side comparison:** `<System>/Study Material/Conditions/` and `<System>/Study Material/Drugs/`
   - **Cross-lecture mechanism / decision pathway:** `<System>/Study Material/Integration/`
   - **Focused concepts, organisms & subject buckets:** `<System>/Study Material/Concepts.md` (or `Concepts/`), `<System>/Study Material/Organisms.md`, and `<System>/Study Material/Topics/`
   - **Source-faithful lecture detail:** `<System>/Lecture/<ID> <Title> - Detailed Notes.md`
   - **Mnemonics:** `<System>/Study Material/Mnemonics.md` and `Other/Mnemonics/Vault - Mnemonics - General Topics.md`

### 2. Metadata and Obsidian Syntax Conventions

- **YAML frontmatter fields:** `title`, `type`, `system`, `lecture_id`, `status`, `exam_unit`, `exam_priority`, `cssclasses`, `source_manifest`.
- **Wikilinks:** Unique notes link by `[[Note Name]]`; shared-basename notes across systems (such as `Comprehensive Study Guide`, `Drug Comparator`, `Mnemonics`, `Organisms`, `Lecture Index`) use full content-root paths like `[[Cardiovascular/Study Material/Mnemonics|Mnemonics]]`.
- **Embedded media:** `![[filename.webp]]` or `![[filename.webp|330]]` resolves to WebP images stored in `<System>/Other/Media/` (typically organized by lecture ID) or `Other/Media/`.
- **Callouts:** `> [!tip]- ...` or `> [!note] ...` are standard Obsidian callouts (`-` means collapsed by default).
- **Bases files (`.base`):** Plain-text YAML query definitions used by Obsidian's core Bases plugin.

### 3. Provenance and Safety Boundaries for AI Agents

- **Read-only by default:** Do not modify, rename, or restructure vault notes unless the user explicitly requests edits. If editing or adding new lectures, read `AGENTS.md` (and `Other/Next-Block Blueprint.md`) first to follow the vault's 5-layer architecture, naming rules, and frontmatter schema.
- **External paths in metadata:** Some files in `<System>/Other/` manifests or `source_manifest` frontmatter fields reference machine-local paths from the original author's computer (such as original professor PDFs or transcripts). Those raw source files are intentionally excluded from this vault copy and will not exist on another machine.
- **Citation discipline:** Always cite the exact vault note path or title when answering from the vault. If a medical question goes beyond what is written in the vault, clearly distinguish vault content from general medical knowledge.
- **Do not edit generated files directly:** `README.md` is generated by `Other/Publishing/build_readme.py`; leave it untouched unless running the publishing scripts intentionally.
