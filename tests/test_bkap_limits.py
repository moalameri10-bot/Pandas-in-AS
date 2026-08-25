import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BkAp import create_BkAp_Network
from BkApOhDB import create_BkAp_OhDB_Network
from BundRArgumente import BundRArgumente


class BkApLimitsTest(unittest.TestCase):
    def test_empty_limits_are_prepared_individually(self):
        arguments = BundRArgumente(str(PROJECT_DIR / "Rules"))
        arguments.current_args = {}

        arguments._prepare_sollwerte(pd.Series({
            "AP/SWmin": "",
            "AP/SWmax": "100",
            "Komma-position": "1",
        }))

        self.assertEqual("BITTE_BESCHALTEN", arguments.current_args["swmin_neu"])
        self.assertEqual("1000", arguments.current_args["swmax_neu"])

    def test_empty_max_does_not_replace_existing_min(self):
        arguments = BundRArgumente(str(PROJECT_DIR / "Rules"))
        arguments.current_args = {}

        arguments._prepare_sollwerte(pd.Series({
            "AP/SWmin": "-10",
            "AP/SWmax": "nan",
            "Komma-position": "0",
        }))

        self.assertEqual("-10", arguments.current_args["swmin_neu"])
        self.assertEqual("BITTE_BESCHALTEN", arguments.current_args["swmax_neu"])

    def test_all_bkap_variants_connect_placeholder_to_min_and_max(self):
        for factory in (create_BkAp_Network, create_BkAp_OhDB_Network):
            with self.subTest(factory=factory.__name__):
                root = ET.Element("networks")
                factory(
                    klarterxtganz="Analogwert",
                    datenpunkt="AAA0001MIxx001",
                    networks=root,
                    signal_art_typ=2,
                    swmin_neu="BITTE_BESCHALTEN",
                    swmax_neu="BITTE_BESCHALTEN",
                    typ_flag="AI_flag_1",
                )

                analog_names = [
                    analog.get("name")
                    for analog in root.findall(".//analog[@type='input']")
                ]
                self.assertEqual(2, analog_names.count("BITTE_BESCHALTEN"))


if __name__ == "__main__":
    unittest.main()
