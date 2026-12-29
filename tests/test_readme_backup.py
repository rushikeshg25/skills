"""Exercise the installed helper's command line in disposable directories."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HELPER = Path(__file__).resolve().parents[1] / "skills/readme-generator/scripts/backup_readme.py"


class ReadmeBackupTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "project"
        self.root.mkdir()
        self.source = self.root / "README.md"
        self.backup = self.root / "README-v1.md"

    def invoke(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, str(HELPER), *args], cwd=self.root, capture_output=True
        )
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_exact_copy_and_repeat(self):
        contents = b"\xef\xbb\xbf# Guide\r\n\r\nno final newline"
        self.source.write_bytes(contents)
        self.invoke()
        first = self.backup.stat()
        self.invoke()
        self.assertEqual(self.backup.stat().st_mtime_ns, first.st_mtime_ns)
        self.assertEqual(self.backup.read_bytes(), contents)
        self.assertEqual(self.source.read_bytes(), contents)

    def test_later_revision_keeps_original_and_can_use_another_name(self):
        self.backup.write_bytes(b"original")
        self.source.write_bytes(b"edited")
        self.invoke(success=False)
        self.invoke("--backup", "README-v2.md")
        self.assertEqual(self.backup.read_bytes(), b"original")
        self.assertEqual((self.root / "README-v2.md").read_bytes(), b"edited")

    def test_rejects_links_including_dangling_destination(self):
        other = self.root / "other"
        self.source.write_bytes(b"source")
        self.backup.symlink_to(other)
        self.invoke(success=False)
        self.assertFalse(other.exists())
        other.write_bytes(b"source")
        self.invoke(success=False)
        self.assertTrue(self.backup.is_symlink())
        self.backup.unlink()
        self.source.unlink()
        self.source.symlink_to(other)
        self.invoke(success=False)
        self.assertFalse(self.backup.exists())
        self.assertEqual(other.read_bytes(), b"source")

    def test_missing_source_hard_links_and_nonlocal_paths(self):
        self.invoke(success=False)
        self.assertFalse(self.backup.exists())
        self.source.write_bytes(b"old")
        self.invoke("--backup", "README.md", success=False)
        self.invoke("--backup", "../outside.md", success=False)
        self.backup.hardlink_to(self.source)
        self.invoke(success=False)
        self.assertEqual(self.source.read_bytes(), b"old")
