from copy import deepcopy
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import pandas as pd


HARDWARE_NAMESPACE = "http://br-automation.co.at/AS/Hardware"
NS = {"hw": HARDWARE_NAMESPACE}


class HardwareGenerator:
    """Erzeugt eine komplette Hardwarekonfiguration aus der DP-Liste."""

    INVALID_VALUES = {"", "0", "nan", "none", "muss", "reserve"}
    IO_COLUMNS = ("Rack", "Modul-Nr.", "Karte", "Typ")
    VERSION = {
        "AI": "1.2.0.0", "AO": "1.3.0.0", "AT": "1.4.0.0",
        "DI": "1.4.0.0", "DO": "1.5.0.0",
        "X20BT9100": "1.3.0.0", "X20BR9300": "1.3.0.0",
        "X20TB12": "1.0.0.0", "X20BM11": "1.1.0.0",
        "X20BM01": "2.2.0.0",
    }

    def __init__(self, template_path):
        self.template_path = Path(template_path)
        self.template_root = ET.parse(self.template_path).getroot()

    @staticmethod
    def buchstabe(number):
        """Liefert a..z, aa..az usw. (0 = a)."""
        if number < 0:
            raise ValueError("Die Modulnummer darf nicht negativ sein")
        result = ""
        while True:
            number, remainder = divmod(number, 26)
            result = chr(ord("a") + remainder) + result
            if number == 0:
                return result
            number -= 1

    @classmethod
    def _valid(cls, value):
        return str(value).strip().lower() not in cls.INVALID_VALUES

    @staticmethod
    def _clean_number(value):
        text = str(value).strip()
        try:
            number = float(text)
        except ValueError:
            return text
        return str(int(number)) if number.is_integer() else text

    @classmethod
    def _project_ust(cls, df):
        if "SPS-Nr." not in df.columns:
            raise ValueError("Spalte 'SPS-Nr.' fehlt für die UST-Bezeichnung")
        for value in df["SPS-Nr."]:
            if not cls._valid(value):
                continue
            try:
                return f"UST{int(float(str(value).strip())):04d}"
            except ValueError as exc:
                raise ValueError(f"Ungültige SPS-Nr.: {value}") from exc
        raise ValueError("Keine gültige SPS-Nr. gefunden")

    @staticmethod
    def _replace_ust_values(root, ust_name):
        for node in root.iter():
            for key, value in list(node.attrib.items()):
                value = re.sub("ust0000", ust_name.lower(), value, flags=re.I)
                if key == "Value" and node.get("ID") == "ConfigurationID":
                    value = value.upper()
                node.set(key, value)

    @staticmethod
    def _connection(module, connector, target, target_connector):
        return ET.SubElement(module, f"{{{HARDWARE_NAMESPACE}}}Connection", {
            "Connector": connector, "TargetModule": target,
            "TargetConnector": target_connector,
        })

    @staticmethod
    def _parameter(module, parameter_id, value):
        return ET.SubElement(module, f"{{{HARDWARE_NAMESPACE}}}Parameter", {
            "ID": parameter_id, "Value": value,
        })

    def _support_module(self, module_type, name, previous_bus=None):
        module = ET.Element(f"{{{HARDWARE_NAMESPACE}}}Module", {
            "Name": name, "Type": module_type, "Version": self.VERSION[module_type],
        })
        if previous_bus:
            self._connection(module, "X2X1", previous_bus, "X2X2")
        return module

    def _device_module(self, module_type, version, name, base_name, terminal_name):
        module = ET.Element(f"{{{HARDWARE_NAMESPACE}}}Module", {
            "Name": name, "Type": module_type, "Version": version,
        })
        self._connection(module, "SS1", terminal_name, "SS")
        self._connection(module, "SL", base_name, "SL1")
        return module

    @staticmethod
    def _append_station(root, device, base, terminal):
        root.extend([device, base, terminal])

    def _append_rack_transition(self, root, rack_number, sequence, previous_bus):
        transmitter_number = (rack_number - 1) * 100 - 1
        receiver_number = (rack_number - 1) * 100

        suffix = self.buchstabe(sequence)
        bt_name = f"X20BT9100-KF{transmitter_number}"
        bt_base = f"X20BM11{suffix}"
        bt_terminal = f"X20TB12{suffix}"
        bt = self._device_module("X20BT9100", self.VERSION["X20BT9100"], bt_name, bt_base, bt_terminal)
        self._append_station(root, bt,
            self._support_module("X20BM11", bt_base, previous_bus),
            self._support_module("X20TB12", bt_terminal))

        sequence += 1
        suffix = self.buchstabe(sequence)
        br_name = f"X20BR9300-KF{receiver_number}"
        br_suffix = self.buchstabe(rack_number - 2) if rack_number > 2 else ""
        br_base = f"X20BM01{br_suffix}"
        br_terminal = f"X20TB12{suffix}"
        br = self._device_module("X20BR9300", self.VERSION["X20BR9300"], br_name, br_base, br_terminal)
        cable_connection = self._connection(br, "X2X1", bt_name, "X2X1")
        ET.SubElement(cable_connection, f"{{{HARDWARE_NAMESPACE}}}Cable", {
            "Type": "X2XCable", "Length": "10", "Version": "1.0.0.3",
        })
        self._append_station(root, br,
            self._support_module("X20BM01", br_base),
            self._support_module("X20TB12", br_terminal))
        return sequence + 1, br_base

    def _io_cards(self, df):
        required = (*self.IO_COLUMNS, "IO-Nr", "Signal-art", "Datenpunkte(14)")
        missing = [column for column in required if column not in df.columns]
        if missing:
            raise ValueError(f"Fehlende Spalten für Hardwareerzeugung: {', '.join(missing)}")
        valid = df[df["Karte"].map(self._valid) & df["Rack"].map(self._valid)
                   & df["Modul-Nr."].map(self._valid)].copy()
        valid["_rack_sort"] = pd.to_numeric(valid["Rack"], errors="coerce")
        valid["_module_sort"] = pd.to_numeric(valid["Modul-Nr."], errors="coerce")
        valid = valid.sort_values(["_rack_sort", "_module_sort", "Typ"], kind="stable")
        return valid.groupby(list(self.IO_COLUMNS), sort=False, dropna=False)

    def build_tree(self, df):
        ET.register_namespace("", HARDWARE_NAMESPACE)
        root = deepcopy(self.template_root)
        self._replace_ust_values(root, self._project_ust(df))

        # Hardware_neu.hw enthält bereits die Stationen a und b.
        sequence = 2
        previous_bus = "X20BM11b"
        previous_rack = None

        for (rack, module_nr, card_type, io_type), rows in self._io_cards(df):
            rack_name = self._clean_number(rack)
            if previous_rack is not None and rack_name != previous_rack:
                try:
                    rack_number = int(float(rack_name))
                except ValueError as exc:
                    raise ValueError(f"Ungültige Racknummer: {rack_name}") from exc
                sequence, previous_bus = self._append_rack_transition(
                    root, rack_number, sequence, previous_bus)

            suffix = self.buchstabe(sequence)
            base_name = f"X20BM11{suffix}"
            terminal_name = f"X20TB12{suffix}"
            io_type_text = str(io_type).strip().upper()
            version = self.VERSION.get(io_type_text)
            if version is None:
                raise ValueError(f"Keine Hardwareversion für Typ '{io_type}' definiert")

            card_type_text = str(card_type).strip()
            module_name = self._clean_number(module_nr)
            card = self._device_module(card_type_text, version,
                f"{card_type_text}-{io_type_text}{module_name}", base_name, terminal_name)
            self._parameter(card, "Supervision", "off")

            is_at = io_type_text == "AT" or card_type_text.upper().startswith("X20AT")
            for _, row in rows.iterrows():
                io_number = self._clean_number(row["IO-Nr"]).zfill(2)
                datapoint = str(row["Datenpunkte(14)"]).strip().lower()
                signal_type = str(row["Signal-art"]).strip().lower()
                if is_at and "reserve" in datapoint:
                    self._parameter(card, f"SensorType{io_number}", "off")
                elif "ma" in signal_type:
                    self._parameter(card, f"ChannelType{io_number}", "0 to 20mA")

            self._append_station(root, card,
                self._support_module("X20BM11", base_name, previous_bus),
                self._support_module("X20TB12", terminal_name))
            previous_bus = base_name
            previous_rack = rack_name
            sequence += 1

        return ET.ElementTree(root)

    def build_HW(self, df):
        """Kompatibler Name aus dem ersten Entwurf."""
        return self.build_tree(df)

    def write(self, df, output_path):
        tree = self.build_tree(df)
        ET.indent(tree, space="  ")
        xml = ET.tostring(tree.getroot(), encoding="unicode")
        content = ('<?xml version="1.0" encoding="utf-8"?>\n'
                   '<?AutomationStudio Version=4.12.2.93 FileVersion="4.9"?>\n'
                   f"{xml}")
        Path(output_path).write_text(content, encoding="utf-8")
