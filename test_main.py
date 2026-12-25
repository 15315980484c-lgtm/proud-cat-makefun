#!/usr/bin/env python3
"""Gate checks: entry.png is a 1024x1024 PNG no larger than 1 MiB."""

import os
import struct
import unittest

import main

HERE = os.path.dirname(os.path.abspath(__file__))
PNG_PATH = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024


class TestEntryPng(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main.main()
        with open(PNG_PATH, "rb") as f:
            cls.data = f.read()

    def test_png_signature(self):
        self.assertEqual(self.data[:8], b"\x89PNG\r\n\x1a\n")

    def test_dimensions_1024x1024(self):
        # IHDR is the first chunk: width/height are big-endian uint32
        # at byte offsets 16 and 20.
        self.assertEqual(self.data[12:16], b"IHDR")
        width, height = struct.unpack(">II", self.data[16:24])
        self.assertEqual((width, height), (1024, 1024))

    def test_size_at_most_1_mib(self):
        self.assertLessEqual(len(self.data), MAX_BYTES)
        self.assertLessEqual(os.path.getsize(PNG_PATH), MAX_BYTES)


if __name__ == "__main__":
    unittest.main()
