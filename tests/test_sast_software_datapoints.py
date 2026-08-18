import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from main import process_group_row
from SastcGenerator import SastcGenerator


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

    def test_sast_files_are_written_without_package_dependency(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            template = json.loads(
                (PROJECT_DIR / "Data" / "st_templates.json").read_text(
                    encoding="utf-8"
                )
            )
            (temp_path / "st_templates.json").write_text(
                json.dumps(template), encoding="utf-8"
            )
            generator = SastcGenerator(temp_dir, 0)
            var_path = temp_path / "SAST.var"
            st_path = temp_path / "SASTCyclic.st"

            generator.build_sast_dateien(var_path, st_path)

            self.assertEqual(generator._build_var_content(), var_path.read_text(encoding="utf-8"))
            self.assertEqual(generator._build_st_content(), st_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
