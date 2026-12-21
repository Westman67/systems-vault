#!/usr/bin/env python3
"""Copy curated repository media into the local MkDocs output tree."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
ALLOWLIST = ROOT / "Other" / "Publishing" / "media-allowlist.txt"
SITE = ROOT / ".site"


def main() -> int:
    copied = 0
    missing = []
    for line in ALLOWLIST.read_text(encoding="utf-8").splitlines():
        rel = line.strip()
        if not rel or rel.startswith("#"):
            continue
        source = ROOT / rel
        if not source.exists():
            missing.append(rel)
            continue
        dest = SITE / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, dest)
        copied += 1
    print({"copied": copied, "missing": len(missing)})
    for rel in missing[:20]:
        print("missing:", rel)
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
