import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BurklimatNG import BurklimatNG


RULES_DIR = PROJECT_DIR / "Rules"


def hardware_row(datapoint, io_type):
    return {
        "Datenpunkte(14)": datapoint,
        "Klartext(maximal 42 Zeichen)": "Betrieb",
        "Typ": io_type,
        "Datentyp": "BkSb" if io_type == "DO" else "BkBp",
        "Einheit": "",
        "Komma-position": "",
        "AP/SWmin": "",
    }


class HardwareGlobalVarTest(unittest.TestCase):
    def generate(self, rows):
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "Global.VAR").write_text("", encoding="utf-8")
            generator = BurklimatNG(str(RULES_DIR), temp_dir)
            return generator.var_global(pd.DataFrame(rows))

    def test_switch_command_with_matching_feedback_creates_value(self):
        result = self.generate([
            hardware_row("LWB0001SBxx070", "DO"),
            hardware_row("LWB0001BMxx070", "DI"),
        ])

        self.assertIn("LWB0001BMxx070_Wert : BOOL;", result)

    def test_switch_command_without_matching_feedback_creates_no_value(self):
        result = self.generate([
            hardware_row("LWB0001SBxx070", "DO"),
        ])

        self.assertNotIn("LWB0001BMxx070_Wert", result)

    def test_feedback_from_other_plant_does_not_match(self):
        result = self.generate([
            hardware_row("LWB0001SBxx070", "DO"),
            hardware_row("LWB0002BMxx070", "DI"),
        ])

        self.assertNotIn("LWB0001BMxx070_Wert", result)

    def test_repeated_switch_command_creates_one_declaration(self):
        result = self.generate([
            hardware_row("LWB0001SBxx070", "DO"),
            hardware_row("LWB0001SBxx070", "DO"),
            hardware_row("LWB0001BMxx070", "DI"),
        ])

        self.assertEqual(1, result.count("LWB0001BMxx070_Wert : BOOL;"))


if __name__ == "__main__":
    unittest.main()
