import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BurklimatNG import BurklimatNG


RULES_DIR = PROJECT_DIR / "Rules"


def hardware_row(datapoint, io_type="DI", datentyp="BkAl"):
    return {
        "Datenpunkte(14)": datapoint,
        "Klartext(maximal 42 Zeichen)": "Meldung",
        "Typ": io_type,
        "Datentyp": datentyp,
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

    def test_digital_input_bkal_uses_almk_name(self):
        result = self.generate([
            hardware_row("LWB0001SMxx070", datentyp="BkAl"),
        ])

        self.assertIn("DI_LWB0001SMxx070_ALMK : BOOL;", result)
        self.assertNotIn("DI_LWB0001SMxx070_Wert", result)

    def test_digital_input_bkbp_uses_wert_name(self):
        result = self.generate([
            hardware_row("LWB0001BMxx070", datentyp="BkBp"),
        ])

        self.assertIn("DI_LWB0001BMxx070_Wert : BOOL;", result)
        self.assertNotIn("DI_LWB0001BMxx070_ALMK", result)

    def test_digital_input_with_other_datentyp_uses_neither_rule(self):
        result = self.generate([
            hardware_row("LWB0001WMxx070", datentyp="BkSb"),
        ])

        self.assertNotIn("DI_LWB0001WMxx070", result)

    def test_repeated_datapoint_creates_one_declaration(self):
        repeated = hardware_row("LWB0001SMxx070", datentyp="BkAl")
        result = self.generate([repeated, repeated.copy()])

        self.assertEqual(1, result.count("DI_LWB0001SMxx070_ALMK : BOOL;"))

    def test_other_hardware_rules_keep_their_names(self):
        result = self.generate([
            hardware_row("LWB0001Txxx070", "AI", "BkAp"),
            hardware_row("LWB0001Gxxx070", "AO", "BkSgSt"),
            hardware_row("LWB0001SBxx070", "DO", "BkSb"),
        ])

        for declaration in (
            "AI_LWB0001Txxx070 : INT;",
            "KL_LWB0001Txxx070 : AInNorm;",
            "LWB0001Txxx070_Wert : INT;",
            "AO_LWB0001Gxxx070 : INT;",
            "M_LWB0001Gxxx070 : INT;",
            "DO_LWB0001SBxx070 : BOOL;",
            "M_LWB0001SBxx070 : BOOL;",
        ):
            self.assertIn(declaration, result)


if __name__ == "__main__":
    unittest.main()
