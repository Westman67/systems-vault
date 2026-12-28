#!/usr/bin/env python3
"""Render the Obsidian vault as GitHub-friendly Markdown under .browse/.

Obsidian notes are never modified. The output mirrors the vault tree:
  Microbiology/Lecture/MB1 ....md  ->  .browse/Microbiology/Lecture/MB1 ....md

Conversions
  [[wikilinks]] / [[a#h|alias]]  -> relative Markdown links
  ![[img.webp|330]]              -> <img src=... width="330">
  > [!type] Title callouts       -> GitHub alerts (> [!NOTE] ...)
  YAML frontmatter               -> one compact metadata line
  %%comments%%, ^block-ids       -> removed ; ==hl== -> <mark>
  ```tikz blocks                 -> collapsed <details>

Usage:  python3 build_github_docs.py [--root VAULT_CONTENT_ROOT] [--out .browse] [--clean]
"""
import argparse
import os
import re
import shutil
import sys
from urllib.parse import quote

EXCLUDE_PARTS = ("/Production/", "/Templates/", "/Agent Instructions/", "/Bases/")
EXCLUDE_FILES = ("CLAUDE.md", "AGENTS.md", "README.md", "SOURCES.md", "START HERE - Obsidian and AI Guide.md")
# Hidden folder: Obsidian and the vault validators skip dot-directories, so the generated copy
# never creates duplicate basenames. GitHub still renders it.
OUT_NAME = ".browse"
OUT_EXT = ".markdown"
MEDIA_EXT = (".webp", ".svg", ".png", ".jpg", ".jpeg", ".gif")
LOCAL_PATH = re.compile(
    r"""(?ix)
    (?<![\w])
    (?:
        /(?:Users|Volumes|private/var/folders)/[^\s"'<>`]+
        | [A-Z]:\\Users\\[^\s"'<>`]+
        | \\\\[^\\/\s]+\\Users\\[^\s"'<>`]+
    )
    """
)

# Obsidian callout type -> GitHub alert (colour family)
ALERT = {
    "summary": "TIP", "abstract": "TIP", "tip": "TIP", "success": "TIP", "check": "TIP", "done": "TIP",
    "note": "NOTE", "info": "NOTE", "question": "NOTE", "quote": "NOTE", "example": "NOTE", "todo": "NOTE",
    "faq": "NOTE", "help": "NOTE", "cite": "NOTE", "hint": "TIP",
    "important": "IMPORTANT",
    "warning": "WARNING", "attention": "WARNING", "bug": "WARNING",
    "danger": "CAUTION", "caution": "CAUTION", "failure": "CAUTION", "fail": "CAUTION", "error": "CAUTION", "missing": "CAUTION",
}
ICON = {"TIP": "💡", "NOTE": "📘", "IMPORTANT": "⭐", "WARNING": "⚠️", "CAUTION": "🛑"}


def is_public(rel):
    if rel in EXCLUDE_FILES or os.path.basename(rel) in EXCLUDE_FILES:
        return False
    if rel.startswith("Other/Mnemonics/"):
        return rel.endswith(".md")
    if rel.startswith(("Other/", ".browse/", "docs/", ".git/", ".claudian/", ".obsidian/")):
        return False
    if any(p in "/" + rel for p in EXCLUDE_PARTS):
        return False
    return rel.endswith(".md")


def slug(h):
    s = h.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.U)
    return s.replace(" ", "-")


def tracked_media(root):
    """Media files known to Git (tracked or staged); used so GitHub pages never show broken images."""
    import subprocess
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "-z"], capture_output=True, text=True, check=True).stdout
    except Exception:
        return None
    return {p.lower() for p in out.split("\0") if p.lower().endswith(MEDIA_EXT)}


class Index:
    def __init__(self, root, only=None):
        self.root = root
        self.only = only  # set of lowercase repo-relative media paths, or None for "all on disk"
        self.notes = {}      # lowercase path-without-ext -> rel path
        self.by_name = {}    # lowercase basename -> [rel paths]
        self.media = {}      # lowercase basename -> rel path
        self.media_path = {}
        self.shareable_media = set()
        allowlist = os.path.join(root, "Other", "Publishing", "media-allowlist.txt")
        if os.path.exists(allowlist):
            with open(allowlist, encoding="utf-8") as f:
                self.shareable_media.update(
                    line.strip() for line in f if line.strip() and not line.startswith("#")
                )
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in (".git", ".obsidian", ".claudian", ".browse", "docs", "node_modules")]
            for f in fn:
                rel = os.path.relpath(os.path.join(dp, f), root).replace(os.sep, "/")
                low = f.lower()
                if low.endswith(".md"):
                    if not is_public(rel) or ".excalidraw" in low:
                        continue
                    key = rel[:-3].lower()
                    self.notes[key] = rel
                    self.by_name.setdefault(os.path.basename(key), []).append(rel)
                elif low.endswith(MEDIA_EXT):
                    if self.only is not None and rel.lower() not in self.only:
                        continue
                    self.media.setdefault(low, rel)
                    self.media_path[rel.lower()] = rel

    def note(self, target):
        t = target.strip().replace("\\", "")
        if t.lower().endswith(".md"):
            t = t[:-3]
        k = t.lower()
        if k in self.notes:
            return self.notes[k]
        base = os.path.basename(k)
        c = self.by_name.get(base)
        if not c:
            return None
        # prefer a unique candidate whose path ends with the requested suffix path
        suffix_matches = [rel for rel in c if rel[:-3].lower().endswith("/" + k) or rel[:-3].lower() == k]
        if len(suffix_matches) == 1:
            return suffix_matches[0]
        if len(c) == 1:
            return c[0]
        # Reject ambiguous bare or partial targets instead of silently linking to the wrong system
        return None

    def image(self, target):
        t = target.strip().replace("\\", "")
        if t.lower() in self.media_path:
            return self.media_path[t.lower()]
        return self.media.get(os.path.basename(t).lower())

    def image_is_shareable(self, rel):
        return rel in self.shareable_media


def docs_rel(source_rel):
    return source_rel[:-3] + OUT_EXT if source_rel.lower().endswith(".md") else source_rel


def relurl(from_rel, to_rel, to_is_docs):
    """Relative URL from docs/<from_rel> to either docs/<to_rel> or repo-root <to_rel>."""
    from_dir = os.path.dirname(OUT_NAME + "/" + from_rel)
    target = (OUT_NAME + "/" + docs_rel(to_rel)) if to_is_docs else to_rel
    r = os.path.relpath(target, from_dir).replace(os.sep, "/")
    return quote(r, safe="/#-._~")


FM = re.compile(r"\A---\n(.*?)\n---\n?", re.S)


def parse_fm(text):
    m = FM.match(text)
    if not m:
        return {}, text
    fm = {}
    key = None
    for line in m.group(1).splitlines():
        if re.match(r"^\s+-\s", line) and key:
            fm.setdefault(key, [])
            if isinstance(fm[key], list):
                fm[key].append(line.split("-", 1)[1].strip().strip("'\""))
            continue
        kv = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if kv:
            key = kv.group(1)
            val = kv.group(2).strip().strip("'\"")
            fm[key] = val if val else []
    return fm, text[m.end():]


def meta_line(fm):
    parts = []
    lid = fm.get("lecture_id")
    if lid:
        parts.append(f"**{lid}**")
    if fm.get("system"):
        parts.append(str(fm["system"]))
    if fm.get("exam_unit"):
        parts.append(f"_{fm['exam_unit']}_")
    if fm.get("lecturer"):
        parts.append(f"👤 {fm['lecturer']}")
    if fm.get("exam_priority"):
        parts.append(f"🎯 {fm['exam_priority']} priority")
    st = fm.get("status")
    if st and st not in ("complete", "active", "generated"):
        parts.append(f"🚧 {st}")
    return ("<sub>" + " · ".join(parts) + "</sub>\n\n") if parts else ""


WIKI = re.compile(r"(!?)\[\[([^\]]+?)\]\]")


def convert_links(text, rel, idx, stats):
    def sub(m):
        bang, inner = m.group(1), m.group(2)
        # split alias on first unescaped or escaped pipe
        parts = re.split(r"\\?\|", inner, maxsplit=1)
        target = parts[0].strip()
        alias = parts[1].strip() if len(parts) > 1 else None
        anchor = None
        if "#" in target:
            target, anchor = target.split("#", 1)
        if bang:
            ext = os.path.splitext(target)[1].lower()
            if ext in MEDIA_EXT:
                src = idx.image(target)
                if not src or not idx.image_is_shareable(src):
                    stats["missing_media"] += 1
                    return f"*(figure not included in the shared copy: {alias or os.path.basename(target)})*"
                url = relurl(rel, src, False)
                width = alias if (alias and alias.isdigit()) else None
                stats["images"] += 1
                if width:
                    return f'<img src="{url}" width="{width}" alt="{os.path.splitext(os.path.basename(target))[0]}">'
                return f'<img src="{url}" alt="{os.path.splitext(os.path.basename(target))[0]}">'
            # note embed -> link
            n = idx.note(target)
            label = alias or os.path.basename(target)
            return f"[{label}]({relurl(rel, n, True)})" if n else label
        if not target:  # same-note anchor
            if anchor and not anchor.startswith("^"):
                return f"[{alias or anchor}](#{slug(anchor)})"
            return alias or ""
        if os.path.splitext(target)[1].lower() in MEDIA_EXT:
            src = idx.image(target)
            if src and idx.image_is_shareable(src):
                return f"[{alias or os.path.basename(target)}]({relurl(rel, src, False)})"
            stats["missing_media"] += 1
            return f"*(figure not included in the shared copy: {alias or os.path.basename(target)})*"
        n = idx.note(target)
        label = alias or (os.path.basename(target) + (f" › {anchor}" if anchor and not anchor.startswith("^") else ""))
        if not n:
            low_target = target.lower()
            if (
                low_target.startswith("other/")
                or "/other/" in low_target
                or low_target.endswith((".json", ".base", ".excalidraw.md"))
            ):
                return label
            stats["unresolved"] += 1
            item = f"{rel} -> {target}"
            if item not in stats["unresolved_targets"]:
                stats["unresolved_targets"].append(item)
            return label
        url = relurl(rel, n, True)
        if anchor and not anchor.startswith("^"):
            url += "#" + slug(anchor)
        stats["links"] += 1
        return f"[{label}]({url})"

    return WIKI.sub(sub, text)


CALL = re.compile(r"^(\s*)>\s*\[!(\w+)\]([+-]?)[ \t]*(.*)$")


def convert_callouts(text):
    out, i, lines = [], 0, text.split("\n")
    while i < len(lines):
        m = CALL.match(lines[i])
        if m and m.group(1) == "":
            ctype = m.group(2).lower()
            title = m.group(4).strip()
            alert = ALERT.get(ctype, "NOTE")
            out.append(f"> [!{alert}]")
            default = ctype.capitalize()
            if title:
                out.append(f"> **{ICON[alert]} {title}**")
                out.append(">")
            else:
                out.append(f"> **{ICON[alert]} {default}**")
                out.append(">")
            i += 1
            while i < len(lines) and lines[i].startswith(">"):
                out.append(lines[i])
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


def cleanup(text):
    text = re.sub(r"%%.*?%%", "", text, flags=re.S)
    text = re.sub(r"(?m)[ \t]+\^[A-Za-z0-9-]+$", "", text)
    text = re.sub(r"==([^=\n]+)==", r"<mark>\1</mark>", text)
    text = re.sub(r"```tikz\n(.*?)```", lambda m: "<details><summary>TikZ diagram source (rendered in Obsidian)</summary>\n\n```latex\n" + m.group(1) + "```\n</details>", text, flags=re.S)
    return text


def convert(path, rel, idx, stats):
    with open(path, encoding="utf-8", errors="replace") as source:
        raw = source.read()
    if "excalidraw-plugin" in raw[:600]:
        return None
    fm, body = parse_fm(raw)
    body = cleanup(body)
    body = convert_callouts(body)
    body = convert_links(body, rel, idx, stats)
    # put the metadata line directly under the first H1 when present
    ml = meta_line(fm)
    m = re.search(r"(?m)^# .+$", body)
    if ml and m:
        body = body[: m.end()] + "\n\n" + ml.rstrip("\n") + "\n" + body[m.end():]
    elif ml:
        body = ml + body
    body = "\n".join(line.rstrip() for line in body.splitlines()).rstrip() + "\n"
    banner = "<!-- Generated by Other/Publishing/build_github_docs.py from the Obsidian note. Edit the source note, not this file. -->\n"
    return banner + body.lstrip("\n")


def local_path_lines(text):
    """Return rendered-text line numbers containing a likely machine-local path."""
    return [
        line_number
        for line_number, line in enumerate(text.splitlines(), start=1)
        if LOCAL_PATH.search(re.sub(r"https?://\S+", "", line, flags=re.IGNORECASE))
    ]


SYSTEMS = [
    ("Cardiovascular", "❤️"), ("Pulmonary", "🫁"), ("Renal", "🧪"), ("Repro", "🌸"), ("Endo", "🦋"),
    ("Heme-Onc", "🩸"), ("Neuro-Psych", "🧠"), ("Immunology", "🛡️"), ("Microbiology", "🦠"),
]
ENTRY = [
    ("Hub", "{s}/{s} Hub"),
    ("Comprehensive Study Guide", "{s}/Study Material/Study Guide/Comprehensive Study Guide"),
    ("Lectures in One Minute", "{s}/Study Material/Study Guide/Lectures in One Minute"),
    ("Emphasized Exam Content", "{s}/Study Material/Study Guide/Emphasized Exam Content"),
    ("Lecture Index", "{s}/Lecture/Lecture Index"),
    ("Condition Comparators", "{s}/Study Material/Conditions/Comparator/Condition Comparators"),
    ("Drug Comparator", "{s}/Study Material/Drugs/Drug Comparator"),
]


def write_index(idx, out):
    lines = ["<!-- Generated by Other/Publishing/build_github_docs.py -->", "# 📚 Systems Vault — Browse Online", "",
             "GitHub-rendered copy of the Obsidian vault. Pick a system, then choose a route:", "",
             "- **First pass:** read the system Hub, then use its Comprehensive Study Guide and one-minute lecture summaries.",
             "- **Exam review:** use Emphasized Exam Content to focus recall, then open the relevant lecture notes.",
             "- **Reasoning practice:** follow an Integration pathway, compare conditions or drugs, and revisit lecture detail where needed.",
             "",
             "| System | " + " | ".join(e[0] for e in ENTRY[:5]) + " |",
             "|---|" + "---|" * len(ENTRY[:5])]
    for name, icon in SYSTEMS:
        cells = []
        for label, pat in ENTRY[:5]:
            n = idx.note(pat.format(s=name))
            cells.append(f"[{label}]({quote(docs_rel(n), safe='/-._~')})" if n else "—")
        lines.append(f"| {icon} **{name}** | " + " | ".join(cells) + " |")
    lines += ["", "> [!NOTE]", "> Wikilinks, callouts and images were converted for GitHub. The original Obsidian notes (with live Bases and full styling) are the source of truth.", ""]
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.md"), "w", encoding="utf-8").write("\n".join(lines))


MAX_RENDER_BYTES = 450_000  # GitHub stops rendering Markdown above ~512 KiB


def write_split(dest, text):
    """Split an oversize note on H2 boundaries into '<name> (part N).md' files plus a small index at <name>.md."""
    chunks = re.split(r"(?m)^(?=## )", text)
    parts, cur = [], ""
    for c in chunks:
        if cur and len((cur + c).encode("utf-8")) > MAX_RENDER_BYTES:
            parts.append(cur)
            cur = ""
        cur += c
    if cur:
        parts.append(cur)
    base = os.path.splitext(os.path.basename(dest))[0]
    d = os.path.dirname(dest)
    names = [f"{base} (part {i + 1}){OUT_EXT}" for i in range(len(parts))]
    first_heading = re.search(r"(?m)^# .+$", parts[0])
    title = first_heading.group(0) if first_heading else f"# {base}"
    idx = [parts[0].split("\n", 1)[0], title, "", "> [!NOTE]",
           f"> This note is large, so GitHub-rendered output is split into {len(parts)} parts.", ""]
    for i, n in enumerate(names):
        idx.append(f"{i + 1}. [Part {i + 1}]({quote(n)})")
    open(dest, "w", encoding="utf-8").write("\n".join(idx).rstrip() + "\n")
    for i, (n, body) in enumerate(zip(names, parts)):
        nav = []
        if i:
            nav.append(f"[← Part {i}]({quote(names[i - 1])})")
        nav.append(f"[Index]({quote(base + OUT_EXT)})")
        if i < len(parts) - 1:
            nav.append(f"[Part {i + 2} →]({quote(names[i + 1])})")
        clean_body = "\n".join(line.rstrip() for line in body.splitlines()).rstrip() + "\n"
        open(os.path.join(d, n), "w", encoding="utf-8").write(" · ".join(nav) + "\n\n" + clean_body)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    ap.add_argument("--out", default=None, help="output dir (default .browse; relative links assume it sits at the repo root)")
    ap.add_argument("--clean", action="store_true")
    ap.add_argument("--all-media", action="store_true", help="link every WebP on disk, even ones not tracked by Git")
    a = ap.parse_args()
    root = a.root
    out = a.out or os.path.join(root, OUT_NAME)
    only = None if a.all_media else tracked_media(root)
    idx = Index(root, only)
    stats = {
        "notes": 0,
        "links": 0,
        "unresolved": 0,
        "unresolved_targets": [],
        "images": 0,
        "missing_media": 0,
        "skipped": 0,
    }
    rendered = []
    private_path_findings = []
    for key, rel in sorted(idx.notes.items()):
        res = convert(os.path.join(root, rel), rel, idx, stats)
        if res is None:
            stats["skipped"] += 1
            continue
        private_path_findings.extend((rel, line) for line in local_path_lines(res))
        rendered.append((rel, res))

    if private_path_findings:
        print({"private_path_findings": len(private_path_findings)})
        for rel, line in private_path_findings[:50]:
            print(f"local_path: {rel}:{line} (match redacted)")
        return 1

    if a.clean and os.path.isdir(out):
        shutil.rmtree(out)
    for rel, res in rendered:
        dest = os.path.join(out, docs_rel(rel))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if len(res.encode("utf-8")) > MAX_RENDER_BYTES:
            write_split(dest, res)
            stats["split"] = stats.get("split", 0) + 1
        else:
            with open(dest, "w", encoding="utf-8") as f:
                f.write(res)
        stats["notes"] += 1
    write_index(idx, out)
    assets_out = os.path.join(out, "assets")
    os.makedirs(assets_out, exist_ok=True)
    for name in ("site.css", "banner.svg"):
        source = os.path.join(root, "Other", "Publishing", "assets", name)
        if os.path.exists(source):
            shutil.copy2(source, os.path.join(assets_out, name))
    summary = {k: v for k, v in stats.items() if k != "unresolved_targets"}
    print(summary)
    for item in stats["unresolved_targets"][:50]:
        print("unresolved:", item)
    return 0


if __name__ == "__main__":
    sys.exit(main())
