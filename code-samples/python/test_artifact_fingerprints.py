# SPDX-License-Identifier: MIT
from dataclasses import replace
import hashlib
from pathlib import Path
import tempfile
import unittest
from artifact_fingerprints import ArtifactRecord, ConversionSpec, file_digest


class FingerprintTests(unittest.TestCase):
    def setUp(self):
        self.spec = ConversionSpec(hashlib.sha256(b"example document").hexdigest(), "example-v1", "text")

    def test_identical_semantic_inputs_have_identical_key(self):
        same = ConversionSpec(self.spec.source_sha256, "example-v1", "text")
        self.assertEqual(self.spec.key(), same.key())

    def test_each_material_input_invalidates(self):
        alternatives = (
            replace(self.spec, source_sha256="0" * 64),
            replace(self.spec, converter_version="example-v2"),
            replace(self.spec, output_format="html"),
        )
        for other in alternatives:
            with self.subTest(other=other):
                self.assertNotEqual(self.spec.key(), other.key())

    def test_observability_metadata_is_outside_the_key(self):
        first = {"inputs": self.spec, "trace_id": "first", "elapsed_ms": 20}
        second = {"inputs": self.spec, "trace_id": "second", "elapsed_ms": 40}
        self.assertEqual(first["inputs"].key(), second["inputs"].key())

    def test_matching_key_and_intact_artifact_reuse(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "output.txt"
            path.write_bytes(b"converted example")
            record = ArtifactRecord(self.spec.key(), file_digest(path))
            self.assertTrue(record.reusable(self.spec, path))
            self.assertFalse(record.reusable(replace(self.spec, converter_version="example-v2"), path))

    def test_corrupt_and_missing_artifacts_do_not_reuse(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "output.txt"
            path.write_bytes(b"converted example")
            record = ArtifactRecord(self.spec.key(), file_digest(path))
            path.write_bytes(b"truncated")
            self.assertFalse(record.reusable(self.spec, path))
            self.assertFalse(record.reusable(self.spec, path.with_name("absent.txt")))

    def test_symlink_is_not_reused(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "output.txt"
            target.write_bytes(b"converted example")
            link = Path(directory) / "link.txt"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("Host cannot create symlinks")
            record = ArtifactRecord(self.spec.key(), file_digest(target))
            self.assertFalse(record.reusable(self.spec, link))

    def test_invalid_specs_are_rejected(self):
        for digest in ("", "not-a-digest", "A" * 64):
            with self.subTest(digest=digest), self.assertRaises(ValueError):
                ConversionSpec(digest, "example-v1", "text")
        with self.assertRaises(ValueError):
            replace(self.spec, converter_version=" ")


if __name__ == "__main__":
    unittest.main()
