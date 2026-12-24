#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "${ROOT}"

python3 -m unittest discover -s Other/Publishing -p 'test_*.py'
python3 Other/Publishing/select_shareable_media.py
python3 Other/Publishing/build_github_docs.py --clean
python3 Other/Publishing/build_readme.py
mkdocs build --clean
python3 Other/Publishing/copy_site_media.py

echo "Site built at ${ROOT}/.site/index.html"
