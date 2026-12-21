#!/usr/bin/env python3
"""Build a curated media allowlist for private collaboration."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Other" / "Publishing" / "media-allowlist.txt"
MEDIA_EXT = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg"}


def include_note(path: Path) -> bool:
    rel = path.relative_to(ROOT).as_posix()
    name = path.name
    return (
        name.endswith(" Hub.md")
        or name.endswith("Comprehensive Study Guide.md")
        or name.endswith("Emphasized Exam Content.md")
        or name.endswith("Lectures in One Minute.md")
        or "Condition Comparators" in name
        or "Conditions Quick HY Review" in name
        or "/Study Material/Conditions/Comparator/" in f"/{rel}"
    )


def main() -> int:
    media = [
        p for p in ROOT.rglob("*")
        if p.is_file()
        and p.suffix.lower() in MEDIA_EXT
        and not any(part in {".git", ".browse", ".site"} for part in p.parts)
    ]
    by_name = {}
    for p in media:
        by_name.setdefault(p.name.lower(), []).append(p)

    selected = set()
    unresolved = set()
    notes = [p for p in ROOT.rglob("*.md") if include_note(p) and ".browse" not in p.parts]
    for note in notes:
        text = note.read_text(encoding="utf-8", errors="replace")
        for target in re.findall(r"!\[\[([^\]|#]+)", text):
            target = target.replace("\\", "").strip()
            if Path(target).suffix.lower() not in MEDIA_EXT:
                continue
            exact = ROOT / target
            if exact.exists():
                selected.add(exact.relative_to(ROOT).as_posix())
                continue
            matches = by_name.get(Path(target).name.lower(), [])
            if matches:
                selected.add(matches[0].relative_to(ROOT).as_posix())
            else:
                unresolved.add(target)

    OUT.write_text(
        "# Curated private-collaboration media. Regenerate with select_shareable_media.py.\n"
        + "\n".join(sorted(selected))
        + "\n",
        encoding="utf-8",
    )
    total = sum((ROOT / p).stat().st_size for p in selected)
    print({"notes_scanned": len(notes), "media": len(selected), "bytes": total, "unresolved": len(unresolved)})
    for item in sorted(unresolved)[:20]:
        print("unresolved:", item)
    return 1 if unresolved else 0


if __name__ == "__main__":
    raise SystemExit(main())
