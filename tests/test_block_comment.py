import sys
import unittest
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BundRArgumente import BundRArgumente


class BlockCommentTest(unittest.TestCase):
    def test_integer_float_io_numbers_are_written_without_decimal(self):
        arguments = BundRArgumente(str(PROJECT_DIR / "Rules"))
        arguments.current_args = {}
        row = pd.Series({
            "Typ": "DI",
            "Modul-Nr.": 302.0,
            "IO-Nr": "1.0",
        })

        arguments._build_block_comment("BkAl", row, "Stoerung")

        self.assertEqual(
            "Stoerung - DI302/1",
            arguments.current_args["klarterxtganz"],
        )

    def test_bkzl_comment_remains_unchanged(self):
        arguments = BundRArgumente(str(PROJECT_DIR / "Rules"))
        arguments.current_args = {}

        arguments._build_block_comment("BkZl", pd.Series(dtype=object), "Zaehler")

        self.assertEqual("Zaehler", arguments.current_args["klarterxtganz"])


if __name__ == "__main__":
    unittest.main()
