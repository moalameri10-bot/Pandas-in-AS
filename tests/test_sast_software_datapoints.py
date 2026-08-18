import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from main import process_group_row


class SastSoftwareDatapointsTest(unittest.TestCase):
    def test_software_datapoint_is_added_to_sast_but_not_ladder(self):
        software_row = pd.Series({
            "Datenpunkte(14)": "AAA0001SMxx001",
            "Datentyp": "BkAl",
            "Klartext(maximal 42 Zeichen)": "Softwaremeldung",
            "Karte": "",
        })
        df = Mock()
        df.is_global_only.return_value = True
        sast = Mock()
        network_element = Mock()

        process_group_row(df, sast, software_row, network_element)

        sast.set_l1_l4_l5.assert_called_once_with(software_row)
        df.build_ladder_diagram.assert_not_called()


if __name__ == "__main__":
    unittest.main()
