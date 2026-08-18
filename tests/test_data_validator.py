import sys
import unittest
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from DataValidator import DataValidationError, DataValidator


def row(datapoint="AAA0001Gxxx001", **overrides):
    values = {
        "Werk": "0160",
        "SPS-Nr.": "0061",
        "Geb.Nr.": 160,
        "Datenpunkte(14)": datapoint,
        "Datentyp": "BkAp",
        "Einheit": "bar",
        "Komma-position": "1",
        "Karte": "X20AI4622",
        "Typ": "AI",
        "Rack": "1",
        "Modul-Nr.": "3",
        "IO-Nr": "1",
        "Signal-art": "4-20 mA",
    }
    values.update(overrides)
    return values


class DataValidatorTest(unittest.TestCase):
    def setUp(self):
        self.validator = DataValidator()

    def test_valid_numeric_strings_are_accepted(self):
        self.assertTrue(self.validator.validate(pd.DataFrame([row()])))

    def test_empty_and_reserve_rows_are_allowed(self):
        empty = {column: "" for column in DataValidator.REQUIRED_COLUMNS}
        reserve = empty | {"Datenpunkte(14)": "Reserve"}
        self.assertTrue(self.validator.validate(pd.DataFrame([empty, reserve])))

    def test_missing_datentyp_and_analog_fields_are_reported_together(self):
        invalid = row(
            Datentyp="",
            Einheit="",
            **{"Signal-art": "", "Komma-position": ""},
        )

        with self.assertRaises(DataValidationError) as context:
            self.validator.validate(pd.DataFrame([invalid]))

        message = str(context.exception)
        self.assertIn("Burklimat-Datentyp fehlt", message)
        self.assertIn("Einheit fehlt für AI", message)
        self.assertIn("Signal-art fehlt für AI", message)
        self.assertIn("Komma-position fehlt für AI", message)

    def test_duplicate_datapoint_and_module_io_are_rejected(self):
        duplicate = row()
        with self.assertRaises(DataValidationError) as context:
            self.validator.validate(pd.DataFrame([duplicate, duplicate]))

        message = str(context.exception)
        self.assertIn("Datenpunkt AAA0001Gxxx001 ist mehrfach vorhanden", message)
        self.assertIn("Rack 1, Modul 3, IO 1 ist mehrfach belegt", message)

    def test_same_io_number_in_different_modules_is_allowed(self):
        rows = [
            row("AAA0001Gxxx001", **{"Modul-Nr.": "3"}),
            row("AAA0001Gxxx002", **{"Modul-Nr.": "4"}),
        ]
        self.assertTrue(self.validator.validate(pd.DataFrame(rows)))

    def test_non_numeric_project_identifiers_are_rejected(self):
        with self.assertRaises(DataValidationError) as context:
            self.validator.validate(pd.DataFrame([row(Werk="BMW")]))

        self.assertIn("Werk muss eine ganze Zahl sein", str(context.exception))

    def test_error_uses_original_excel_row_after_dataframe_sorting(self):
        dataframe = pd.DataFrame([
            row("AAA0001Gxxx002"),
            row("AAA0001Gxxx001", Datentyp=""),
        ]).iloc[::-1].reset_index(drop=True)
        source_rows = {
            "AAA0001Gxxx002": [12],
            "AAA0001Gxxx001": [37],
        }

        with self.assertRaises(DataValidationError) as context:
            self.validator.validate(dataframe, source_rows)

        self.assertIn(
            "Excel-Zeile 37 (AAA0001Gxxx001): Burklimat-Datentyp fehlt",
            str(context.exception),
        )


if __name__ == "__main__":
    unittest.main()
