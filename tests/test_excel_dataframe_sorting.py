import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from ExcelDataFrame import ExcelDataFrame


class ExcelDataFrameSortingTest(unittest.TestCase):
    def setUp(self):
        self.excel = ExcelDataFrame.__new__(ExcelDataFrame)
        self.excel.logger = Mock()

    def test_numeric_sort_preserves_original_values(self):
        source = pd.DataFrame({
            "Modul-Nr.": ["010", "2", "Text", "001"],
            "Datenpunkt": ["A", "B", "C", "D"],
        })

        result = self.excel.sort_ascending("Modul-Nr.", source)

        self.assertEqual(["001", "2", "010", "Text"], result["Modul-Nr."].tolist())
        self.assertEqual(["D", "B", "A", "C"], result["Datenpunkt"].tolist())
        self.assertEqual(["010", "2", "Text", "001"], source["Modul-Nr."].tolist())

    def test_keep_first_rows_preserves_header_values(self):
        source = pd.DataFrame({
            "Rack": ["MUSS", "10", "2"],
            "Datenpunkt": ["Kopf", "A", "B"],
        })

        result = self.excel.sort_ascending("Rack", source, keep_first_rows=1)

        self.assertEqual(["MUSS", "2", "10"], result["Rack"].tolist())
        self.assertEqual(["Kopf", "B", "A"], result["Datenpunkt"].tolist())

    def test_missing_sort_column_has_clear_error(self):
        with self.assertRaisesRegex(KeyError, "Sortierspalten fehlen: Rack"):
            self.excel.sort_ascending("Rack", pd.DataFrame({"Andere": [1]}))


if __name__ == "__main__":
    unittest.main()
