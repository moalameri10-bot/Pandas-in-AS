from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as ET


SW_CONFIGURATION_NAMESPACE = "http://br-automation.co.at/AS/SwConfiguration"
NS = {"sw": SW_CONFIGURATION_NAMESPACE}


class SwConfigurationGenerator:
    """Erzeugt Cpu.sw und registriert alle erkannten Anlagen als Tasks."""

    INVALID_GROUPS = {"", "reserve", "nan", "muss"}

    def __init__(self, template_path):
        self.template_path = Path(template_path)
        self.template_root = ET.parse(self.template_path).getroot()

    @classmethod
    def plant_names(cls, df):
        datapoints = df["Datenpunkte(14)"].astype(str).str.strip()
        names = {
            datapoint[:7].replace(" ", "_")
            for datapoint in datapoints
            if datapoint.lower() not in cls.INVALID_GROUPS
        }
        return sorted(name for name in names if name.lower() not in cls.INVALID_GROUPS)

    def build_tree(self, df):
        ET.register_namespace("", SW_CONFIGURATION_NAMESPACE)
        root = deepcopy(self.template_root)
        cyclic_4 = root.find("sw:TaskClass[@Name='Cyclic#4']", NS)
        cyclic_5 = root.find("sw:TaskClass[@Name='Cyclic#5']", NS)
        if cyclic_4 is None or cyclic_5 is None:
            raise ValueError(
                f"TaskClass 'Cyclic#4' oder 'Cyclic#5' fehlt in {self.template_path}"
            )

        for task in list(cyclic_4):
            source = str(task.get("Source", ""))
            if source.startswith(("Anwendung.Anlagen.", "Anwendung.Hardware.")):
                cyclic_4.remove(task)

        for task in list(cyclic_5):
            source = str(task.get("Source", ""))
            if source.startswith(("Anwendung.Anlagen.", "Anwendung.Hardware.")):
                cyclic_5.remove(task)

        for plant_name in self.plant_names(df):
            task = ET.Element(
                f"{{{SW_CONFIGURATION_NAMESPACE}}}Task",
                {
                    "Name": plant_name,
                    "Source": f"Anwendung.Hardware.{plant_name}.prg",
                    "Memory": "UserROM",
                    "Language": "IEC",
                    "Debugging": "true",
                },
            )
            cyclic_5.append(task)

        return ET.ElementTree(root)

    def write(self, df, output_path):
        tree = self.build_tree(df)
        ET.indent(tree, space="  ")
        xml = ET.tostring(tree.getroot(), encoding="unicode")
        content = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<?AutomationStudio FileVersion="4.9"?>\n'
            f"{xml}"
        )
        Path(output_path).write_text(content, encoding="utf-8")
