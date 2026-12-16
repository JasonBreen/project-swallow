"""Synthetic public-file checks. No reference files or remote services required."""

import unittest
from unittest.mock import patch

from scripts import check_public_files as policy


class PublicFilesTests(unittest.TestCase):
    def test_private_paths(self):
        for name in (
            "discs/unknown.txt", "discs/README.MD", "disc.7z.001", "GAME.7Z.003",
            "sample.tar.bz2", "test.BIN", "nested/game.Iso", "disc.cue",
            "tmp/captures/001.png", "recordings/raw/a.txt", "memory-dumps/trace",
            "generated/a.c", "SLPS_000.00", "nested/SLUS_213.46", ".lfsconfig",
        ):
            with self.subTest(name=name):
                self.assertTrue(policy.private_path(name))

    def test_reviewed_metadata_and_source(self):
        for name in (
            "discs/manifest.json", "discs/supplementary-manifest.json", "discs/README.md",
            "docs/reports/jp1.json", "config/splat/ac3.yaml", "runtime/src/core.c",
            "docs/captures.md", "tests/test_bin.py",
        ):
            with self.subTest(name=name):
                self.assertFalse(policy.private_path(name))

    def test_pointer_in_index_even_if_renamed(self):
        pointer = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"a" * 64 + b"\nsize 9\n"
        metadata = b'{"sha256": "' + b"a" * 64 + b'"}\n'
        blobs = {b"1" * 40: pointer, b"2" * 40: metadata}
        index = (
            b"100644 " + b"1" * 40 + b" 0\tinnocent name.txt\0"
            b"100644 " + b"2" * 40 + b" 0\tdiscs/manifest.json\0"
        )
        headers = {oid: oid + b" blob %d\n" % len(body) for oid, body in blobs.items()}
        batch = b"".join(headers[oid] + body + b"\n" for oid, body in blobs.items())
        with patch.object(policy, "git", side_effect=[index, b"".join(headers.values()), batch]):
            self.assertEqual(policy.check_index(), ["Git LFS pointer 'innocent name.txt'"])
