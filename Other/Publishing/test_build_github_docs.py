import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import build_github_docs


class LocalPathPreflightTests(unittest.TestCase):
    def test_detects_macos_and_windows_user_paths_by_line(self):
        rendered = (
            "Safe note text\n"
            "Source: /Users/alex/Documents/lecture.pdf\n"
            r"Backup: C:\Users\student\Downloads\slides.pdf" "\n"
            r"Archive: \\laptop\Users\student\Desktop\notes.md"
        )

        self.assertEqual(build_github_docs.local_path_lines(rendered), [2, 3, 4])

    def test_ignores_common_system_paths_and_urls(self):
        rendered = (
            "Use /dev/null in this shell example.\n"
            "Reference: https://example.com/Users/path/guide\n"
            "Relative source: Other/Production/manifest.json"
        )

        self.assertEqual(build_github_docs.local_path_lines(rendered), [])

    def test_omits_unallowlisted_media_and_renders_allowlisted_media(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            image = root / "Figures" / "diagram.webp"
            image.parent.mkdir()
            image.write_bytes(b"webp")
            index = build_github_docs.Index(str(root), only=None)
            stats = {"missing_media": 0, "images": 0}
            note = "[[Figures/diagram.webp|Open figure]]"
            embed = "![[Figures/diagram.webp|Open figure]]"

            omitted = build_github_docs.convert_links(note, "notes.md", index, stats)
            self.assertIn("figure not included in the shared copy", omitted)
            omitted_embed = build_github_docs.convert_links(embed, "notes.md", index, stats)
            self.assertIn("figure not included in the shared copy", omitted_embed)
            self.assertEqual(stats["missing_media"], 2)

            index.shareable_media.add("Figures/diagram.webp")
            included = build_github_docs.convert_links(note, "notes.md", index, stats)
            self.assertIn("[Open figure](", included)
            included_embed = build_github_docs.convert_links(embed, "notes.md", index, stats)
            self.assertIn('<img src="', included_embed)
            self.assertEqual(stats["images"], 1)

    def test_preflight_fails_before_cleaning_existing_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "repo"
            note = root / "Sample" / "Sample Hub.md"
            output = Path(temp) / ".browse"
            note.parent.mkdir(parents=True)
            note.write_text(
                "# Sample\n\nDo not publish /Users/alex/private/lecture.pdf.\n",
                encoding="utf-8",
            )
            output.mkdir()
            sentinel = output / "keep.markdown"
            sentinel.write_text("existing output", encoding="utf-8")

            args = [
                "build_github_docs.py",
                "--root", str(root),
                "--out", str(output),
                "--clean",
            ]
            log = io.StringIO()
            with (
                patch.object(sys, "argv", args),
                patch("subprocess.check_output", return_value=""),
                patch.object(build_github_docs, "tracked_media", return_value=None),
                contextlib.redirect_stdout(log),
            ):
                result = build_github_docs.main()

            self.assertEqual(result, 1)
            self.assertEqual(sentinel.read_text(encoding="utf-8"), "existing output")
            self.assertIn("Sample/Sample Hub.md:", log.getvalue())
            self.assertNotIn("/Users/alex/private/lecture.pdf", log.getvalue())

    def test_ambiguous_bare_basename_returns_none_while_full_path_resolves(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for sys_name in ("Cardiovascular", "Renal"):
                p = root / sys_name / "Study Material" / "Mnemonics.md"
                p.parent.mkdir(parents=True)
                p.write_text(f"# Mnemonics\n", encoding="utf-8")
            index = build_github_docs.Index(str(root), only=None)
            self.assertIsNone(index.note("Mnemonics"))
            self.assertEqual(
                index.note("Cardiovascular/Study Material/Mnemonics"),
                "Cardiovascular/Study Material/Mnemonics.md",
            )
            self.assertEqual(
                index.note("Renal/Study Material/Mnemonics"),
                "Renal/Study Material/Mnemonics.md",
            )


if __name__ == "__main__":
    unittest.main()
