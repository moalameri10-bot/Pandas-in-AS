import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import Mock

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BundRLD import BundRLD
from NetzWerke import create_default_registry
from Networks import Networks
from PathManager import PathManager


class SammelstoerungLdTest(unittest.TestCase):
    def build_bund(self):
        bund = BundRLD.__new__(BundRLD)
        bund.logger = Mock()
        bund.registry = create_default_registry()
        bund.df = pd.DataFrame([
            {
                "Datenpunkte(14)": "AAA0001STOE100",
                "Datentyp": "BkAl",
                "Klartext(maximal 42 Zeichen)": "Sammelstoermeldung AAA0001",
            },
            {
                "Datenpunkte(14)": "BBB0001STOE100",
                "Datentyp": "BkAl",
                "Klartext(maximal 42 Zeichen)": "Sammelstoermeldung BBB0001",
            },
            {
                "Datenpunkte(14)": "AAA0001STOE100",
                "Datentyp": "BkAl",
                "Klartext(maximal 42 Zeichen)": "Duplikat",
            },
            {
                "Datenpunkte(14)": "AAA0001SMxx001",
                "Datentyp": "BkAl",
                "Klartext(maximal 42 Zeichen)": "Andere Stoerung",
            },
        ])
        return bund

    def test_all_sammelstoerungen_share_one_sast_cyclic_file(self):
        bund = self.build_bund()
        networks = Networks()
        networks.set_networks()
        bund.build_sammelstoerung_networks(networks.element)

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir, "SAST", "Cyclic.ld")
            output.parent.mkdir()
            bund.create_ld_file(output, networks.get_networks())
            content = output.read_text(encoding="utf-8")

        xml = content.split(
            "<!-- Automation Studio Generated XML Section -->\n", 1
        )[1].rsplit("\nEND_PROGRAM", 1)[0]
        root = ET.fromstring(xml)
        headers = root.findall("./network/row/functionblock[@position='header']")
        names = [header.get("name") for header in headers]

        self.assertEqual(["AAA0001STOE100", "BBB0001STOE100"], names)
        self.assertTrue(all(header.get("type") == "BkAl" for header in headers))
        self.assertNotIn("AAA0001SMxx001", content)

    def test_configured_output_path_is_sast_cyclic_ld(self):
        paths = PathManager()
        paths.build_projekt()
        result = paths.build(create_missing=False)

        self.assertEqual(
            PROJECT_DIR / "SPS_Import_Dateien" / "SASTBK" / "Cyclic.ld",
            Path(result["sast_ld_path"]),
        )


if __name__ == "__main__":
    unittest.main()
