import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from BundRArgumente import BundRArgumente
from NetzWerke import NetworkType, create_default_registry


def structure(element):
    return element.tag, element.attrib, [structure(child) for child in element]


class BkSbKlVariantsTest(unittest.TestCase):
    def test_networks_match_cyclic_reference(self):
        reference = ET.parse(PROJECT_DIR / "tests/fixtures/bksbkl_variants.xml")
        registry = create_default_registry()
        for expected in reference.getroot():
            with self.subTest(variant=expected.get("comment")):
                root = ET.Element("networks")
                registry.execute(
                    NetworkType(expected.get("comment")),
                    klarterxtganz=expected.get("comment"),
                    datenpunkt=expected.find(".//functionblock").get("name"),
                    networks=root,
                    typ_flag=expected.get("label"),
                    rmv=1,
                    constantelfz="CONST_Lfz_KlappeAufZu",
                )
                self.assertEqual(structure(expected), structure(root[0]))

    def test_selection_for_all_bm_and_oe_combinations(self):
        for bm, oe, expected in [
            (False, False, "BkSbKlOhBM"),
            (False, True, "BkSbKlOhBM"),
            (True, False, "BkSbKlOhOe"),
            (True, True, "BkSbKl"),
        ]:
            with self.subTest(bm=bm, oe=oe):
                arguments = BundRArgumente(str(PROJECT_DIR / "Rules"))
                arguments.current_args = {}
                datapoints = {"ABC0002SBxx099"}
                if bm:
                    datapoints.update({"ABC0002BMxx099", "ABC0002BMxx100"})
                if oe:
                    datapoints.add("ABC0002OExx099")
                actual = arguments._check_specific_type(
                    "BkSbKl", {"Datenpunkte(14)": "ABC0002SBxx099"}, datapoints
                )
                self.assertEqual(expected, actual)

    def test_oh_oe_uses_dynamic_names_and_missing_rmv_placeholder(self):
        root = ET.Element("networks")
        create_default_registry().execute(
            NetworkType("BkSbKlOhOe"), networks=root,
            klarterxtganz="Klappe & Test", datenpunkt="ABC0002SBxx099",
            typ_flag="DO_flag_9", rmv=0, constantelfz="CUSTOM_LFZ",
        )
        names = {element.get("name") for element in root.iter()}
        self.assertTrue({"ABC0002BMxx100_Wert", "ABC0002BMxx099_Wert",
                         "BITTE BESCHALTEN", "CUSTOM_LFZ",
                         "M_ABC0002SBxx099", "DO_ABC0002SBxx099"} <= names)
        self.assertFalse(any("OExx" in name for name in names if name))
        ET.fromstring(ET.tostring(root))


if __name__ == "__main__":
    unittest.main()
