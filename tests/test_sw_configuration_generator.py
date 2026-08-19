import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from SwConfigurationGenerator import (
    NS,
    SwConfigurationGenerator,
)


class SwConfigurationGeneratorTest(unittest.TestCase):
    def test_each_detected_plant_gets_a_hardware_task(self):
        dataframe = pd.DataFrame({
            "Datenpunkte(14)": [
                "NSx0061SMxx001",
                "DHK0001Gxxx001",
                "NSx0061STOE100",
                "Reserve",
                "",
            ]
        })
        generator = SwConfigurationGenerator(PROJECT_DIR / "Data" / "Cpu.sw")

        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "Cpu.sw"
            generator.write(dataframe, output)
            root = ET.parse(output).getroot()

        cyclic_5 = root.find("sw:TaskClass[@Name='Cyclic#5']", NS)
        tasks = cyclic_5.findall("sw:Task", NS)
        plant_tasks = [
            task for task in tasks
            if str(task.get("Source", "")).startswith("Anwendung.Hardware.")
        ]

        self.assertEqual(["DHK0001", "NSx0061"], [task.get("Name") for task in plant_tasks])
        self.assertEqual(
            [
                "Anwendung.Hardware.DHK0001.prg",
                "Anwendung.Hardware.NSx0061.prg",
            ],
            [task.get("Source") for task in plant_tasks],
        )
        self.assertTrue(all(task.get("Memory") == "UserROM" for task in plant_tasks))
        self.assertTrue(all(task.get("Language") == "IEC" for task in plant_tasks))
        self.assertTrue(all(task.get("Debugging") == "true" for task in plant_tasks))

    def test_static_configuration_from_template_is_preserved(self):
        dataframe = pd.DataFrame({"Datenpunkte(14)": ["AAA0001Gxxx001"]})
        generator = SwConfigurationGenerator(PROJECT_DIR / "Data" / "Cpu.sw")
        root = generator.build_tree(dataframe).getroot()

        cyclic_4 = root.find("sw:TaskClass[@Name='Cyclic#4']", NS)
        task_names = [task.get("Name") for task in cyclic_4.findall("sw:Task", NS)]
        self.assertIn("modbus", task_names)
        self.assertIn("Allgemein", task_names)
        self.assertIn("IOMON", task_names)
        self.assertIn("SAST", task_names)
        self.assertNotIn("NSx0061a", task_names)
        cyclic_5 = root.find("sw:TaskClass[@Name='Cyclic#5']", NS)
        self.assertEqual(
            ["AAA0001"],
            [task.get("Name") for task in cyclic_5.findall("sw:Task", NS)],
        )
        self.assertIsNotNone(root.find("sw:Binaries", NS))
        self.assertIsNotNone(root.find("sw:Libraries", NS))


if __name__ == "__main__":
    unittest.main()
