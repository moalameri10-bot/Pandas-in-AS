import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BundRLD import BundRLD
from BurklimatNG import BurklimatNG


RULES_DIR = PROJECT_DIR / "Rules"


def row(datapoint, datentyp, hardware=""):
    return pd.Series({
        "Datenpunkte(14)": datapoint,
        "Datentyp": datentyp,
        "Karte": hardware,
    })


class GlobalOnlyFilterTest(unittest.TestCase):
    def test_empty_hardware_regular_datapoint_is_global_only(self):
        self.assertTrue(BundRLD.is_global_only(
            row("AAA0001SMxx001", "BkAl")
        ))

    def test_empty_hardware_bkzl_is_still_processed(self):
        self.assertFalse(BundRLD.is_global_only(
            row("AAA0001ZAEx001", "BkZl")
        ))

    def test_empty_hardware_sammelstoerung_is_still_processed(self):
        self.assertFalse(BundRLD.is_global_only(
            row("AAA0001STOE100", "BkAl")
        ))

    def test_existing_hardware_is_still_processed(self):
        self.assertFalse(BundRLD.is_global_only(
            row("AAA0001SMxx001", "BkAl", "X20DI9371")
        ))

    def test_global_only_row_creates_no_ladder_network(self):
        bund = BundRLD.__new__(BundRLD)
        bund.registry = Mock()

        bund.build_ladder_diagram(
            row("AAA0001SMxx001", "BkAl"), Mock()
        )

        bund.registry.execute.assert_not_called()

    def test_global_only_row_remains_in_global_variables(self):
        global_row = {
            **row("AAA0001SMxx001", "BkAl").to_dict(),
            "Typ": "",
            "Klartext(maximal 42 Zeichen)": "Meldung ohne Hardware",
            "Einheit": "",
            "Komma-position": "",
            "AP/SWmin": "",
            "AP/SWmax": "",
            "SWaut": "",
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "Global.VAR").write_text("", encoding="utf-8")
            generator = BurklimatNG(str(RULES_DIR), temp_dir)
            result = generator.var_global(pd.DataFrame([global_row]))

        self.assertIn("AAA0001SMxx001 : BkAl", result)

    def test_each_plant_gets_its_own_var_block(self):
        rows = []
        for datapoint in ("AAA0001SMxx001", "BBB0002SMxx001"):
            rows.append({
                **row(datapoint, "BkAl").to_dict(),
                "Typ": "",
                "Klartext(maximal 42 Zeichen)": "Softwaremeldung",
                "Einheit": "",
                "Komma-position": "",
                "AP/SWmin": "",
                "AP/SWmax": "",
                "SWaut": "",
            })

        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "Global.VAR").write_text(
                "(* Globale Vorlage *)", encoding="utf-8"
            )
            generator = BurklimatNG(str(RULES_DIR), temp_dir)
            result = generator.var_global(pd.DataFrame(rows))

        self.assertIn("VAR (* Anlage AAA0001 *)", result)
        self.assertIn("VAR (* Anlage BBB0002 *)", result)
        self.assertEqual(2, result.count("END_VAR"))


if __name__ == "__main__":
    unittest.main()
