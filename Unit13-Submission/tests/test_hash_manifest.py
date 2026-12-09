import tempfile
import unittest
from pathlib import Path

from tools.hash_manifest import verify_manifest, write_manifest


class HashManifestTests(unittest.TestCase):
    def test_manifest_verifies_and_detects_tampering(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            evidence = root / "raw-evidence"
            evidence.mkdir()
            sample = evidence / "sample.txt"
            sample.write_text("original\n", encoding="utf-8")

            self.assertEqual(write_manifest(root), 1)
            self.assertEqual(verify_manifest(root), 1)

            sample.write_text("changed\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
                verify_manifest(root)

    def test_manifest_detects_unlisted_file(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            (root / "one.txt").write_text("one\n", encoding="utf-8")
            write_manifest(root)
            (root / "two.txt").write_text("two\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "file set mismatch"):
                verify_manifest(root)


if __name__ == "__main__":
    unittest.main()
