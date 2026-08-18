import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from HardwareGenerator import HARDWARE_NAMESPACE, HardwareGenerator


NS = {"hw": HARDWARE_NAMESPACE}


class HardwareGeneratorTest(unittest.TestCase):
    def build_dataframe(self):
        return pd.DataFrame([
            {
                "SPS-Nr.": "61",
                "Rack": "1",
                "Modul-Nr.": "3",
                "Karte": "X20AI4622",
                "Typ": "AI",
                "IO-Nr": "1",
                "Signal-art": "0-20 mA",
            },
            {
                "SPS-Nr.": "61",
                "Rack": "1",
                "Modul-Nr.": "3",
                "Karte": "X20AI4622",
                "Typ": "AI",
                "IO-Nr": "2",
                "Signal-art": "0-10 V",
            },
            {
                "SPS-Nr.": "61",
                "Rack": "2",
                "Modul-Nr.": "101",
                "Karte": "X20DI9371",
                "Typ": "DI",
                "IO-Nr": "1",
                "Signal-art": "",
            },
        ])

    def test_cards_channels_rack_couplers_and_ust_are_generated(self):
        generator = HardwareGenerator(PROJECT_DIR / "Data" / "Hardware.hw")

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "Hardware.hw"
            generator.write(self.build_dataframe(), output)
            root = ET.parse(output).getroot()

        ai = root.find("hw:Module[@Name='X20AI4622-AI3']", NS)
        self.assertIsNotNone(ai)
        self.assertEqual("X20AI4622", ai.get("Type"))
        channel = ai.find("hw:Parameter[@ID='ChannelType01']", NS)
        self.assertEqual("0 to 20mA", channel.get("Value"))
        self.assertIsNone(ai.find("hw:Parameter[@ID='ChannelType02']", NS))

        self.assertIsNotNone(root.find("hw:Module[@Name='X20BT9100-KF99']", NS))
        self.assertIsNotNone(root.find("hw:Module[@Name='X20BR9300-KF100']", NS))
        self.assertIsNotNone(root.find("hw:Module[@Name='X20DI9371-DI101']", NS))

        plc = root.find("hw:Module[@Name='PLC1']", NS)
        hostnames = [
            parameter.get("Value")
            for parameter in plc.findall(".//hw:Parameter[@ID='HostName']", NS)
        ]
        self.assertEqual(["ust0061", "ust0061"], hostnames)
        configuration = plc.find("hw:Parameter[@ID='ConfigurationID']", NS)
        self.assertEqual("UST0061", configuration.get("Value"))


if __name__ == "__main__":
    unittest.main()
