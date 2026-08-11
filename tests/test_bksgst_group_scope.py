import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BundRArgumente import BundRArgumente
from BundRLD import BundRLD
from NetzWerke import NetworkType


RULES_DIR = PROJECT_DIR / "Rules"


def row(datapoint, signal_art="0-10V"):
    return pd.Series({
        "Datenpunkte(14)": datapoint,
        "Datentyp": "BkSgSt",
        "Klartext(maximal 42 Zeichen)": "Sollwert",
        "Karte": "X20AO4622",
        "Typ": "AO",
        "Modul-Nr.": "1",
        "IO-Nr": "1",
        "AP/SWmin": "0",
        "AP/SWmax": "100",
        "Komma-position": "0",
        "Signal-art": signal_art,
    })


class BkSgStGroupScopeTest(unittest.TestCase):
    def resolve(self, datapoint, group_datapoints):
        arguments = BundRArgumente(str(RULES_DIR))
        resolved = arguments.build_arguments(
            row(datapoint), "BkSgSt", "Sollwert", set(group_datapoints)
        )
        return resolved, arguments.current_args

    def test_two_plants_without_istwert_use_ohg(self):
        foreign_istwert = "AAA0001GxxR050"

        first_type, first_args = self.resolve(
            "AAA0001Gxxx050", {"AAA0001Gxxx050"}
        )
        second_type, second_args = self.resolve(
            "BBB0001Gxxx050", {"BBB0001Gxxx050", foreign_istwert}
        )

        self.assertEqual("BkSgStOhG", first_type)
        self.assertEqual("BkSgStOhG", second_type)
        self.assertEqual(0, first_args["ist_wert"])
        self.assertEqual(0, second_args["ist_wert"])

    def test_plant_with_matching_istwert_uses_normal_network(self):
        resolved, arguments = self.resolve(
            "CCC0001Gxxx050",
            {"CCC0001Gxxx050", "CCC0001GxxR050"},
        )

        self.assertEqual("BkSgSt", resolved)
        self.assertEqual(1, arguments["ist_wert"])

    def test_ladder_processing_passes_only_current_group_datapoints(self):
        bund = BundRLD.__new__(BundRLD)
        bund.logger = Mock()
        bund.registry = Mock()
        bund.argumente = BundRArgumente(str(RULES_DIR))
        bund.dp_set = {"AAA0001Gxxx050", "AAA0001GxxR050", "BBB0001Gxxx050"}
        bund.group_dp_set = {"BBB0001Gxxx050"}

        bund.build_ladder_diagram(row("BBB0001Gxxx050"), Mock())

        self.assertEqual(NetworkType.BKSGST_OHG, bund.datentyp)
        self.assertEqual(0, bund.current_args["ist_wert"])
        bund.registry.execute.assert_called_once()

    def test_signal_type_is_independent_of_plant_order(self):
        plants = [
            ("DHK0001Gxxx050", "2 - 10 V", 3),
            ("LWP0001Gxxx070", "0-10V", 1),
        ]

        for ordered_plants in (plants, list(reversed(plants))):
            arguments = BundRArgumente(str(RULES_DIR))
            actual = []
            for datapoint, signal_art, expected_signal_type in ordered_plants:
                resolved = arguments.build_arguments(
                    row(datapoint, signal_art),
                    "BkSgSt",
                    "Sollwert",
                    {datapoint},
                )
                actual.append(
                    (resolved, arguments.current_args["signal_art_typ"])
                )

            self.assertEqual(
                [("BkSgStOhG", item[2]) for item in ordered_plants],
                actual,
            )


if __name__ == "__main__":
    unittest.main()
