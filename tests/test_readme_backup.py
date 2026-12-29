"""Exercise the installed helper's command line in disposable directories."""

import os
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

    @unittest.skipUnless(os.name == "posix", "requires a per-process file size limit")
    def test_interrupted_copy_leaves_no_partial_backup_and_can_retry(self):
        contents = b"Test output for a README.\n" * 12
        self.source.write_bytes(contents)
        # Limit only the child. Its first write succeeds partially, then fails.
        limited_copy = """
import resource, runpy, signal, sys
signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
resource.setrlimit(resource.RLIMIT_FSIZE, (12, 12))
runpy.run_path(sys.argv.pop(), run_name="__main__")
"""
        result = subprocess.run(
            [sys.executable, "-c", limited_copy, str(HELPER)], cwd=self.root, capture_output=True
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(b"Backup stopped", result.stderr)
        self.assertEqual(list(self.root.iterdir()), [self.source])
        self.assertEqual(self.source.read_bytes(), contents)
        self.invoke()
        self.assertEqual(self.backup.read_bytes(), contents)

    def test_later_revision_keeps_original_and_can_use_another_name(self):
        self.backup.write_bytes(b"original")
        self.source.write_bytes(b"edited")
        self.invoke(success=False)
        self.invoke("--backup", "README-v2.md")
        self.assertEqual(self.backup.read_bytes(), b"original")
        self.assertEqual((self.root / "README-v2.md").read_bytes(), b"edited")

    def test_competing_backups_keep_one_complete_copy(self):
        other = self.root / "other.md"
        self.source.write_bytes(b"first" * 1000)
        other.write_bytes(b"second" * 1000)
        processes = [
            subprocess.Popen(
                [sys.executable, str(HELPER), path.name],
                cwd=self.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
            for path in (self.source, other)
        ]
        outputs = [process.communicate(timeout=10) for process in processes]
        codes = [process.returncode for process in processes]
        self.assertCountEqual(codes, [0, 1], outputs)
        winner = (self.source, other)[codes.index(0)]
        self.assertEqual(self.backup.read_bytes(), winner.read_bytes())
        self.assertCountEqual(self.root.iterdir(), [self.source, other, self.backup])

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
