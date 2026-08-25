from copy import deepcopy
from pathlib import Path
import re
import xml.etree.ElementTree as ET

import pandas as pd


HARDWARE_NAMESPACE = "http://br-automation.co.at/AS/Hardware"
NS = {"hw": HARDWARE_NAMESPACE}


class HardwareGenerator:
    """Erzeugt die Automation-Studio-Hardwarekonfiguration aus der DP-Liste."""

    INVALID_VALUES = {"", "0", "nan", "muss", "reserve"}
    IO_COLUMNS = ("Rack", "Modul-Nr.", "Karte", "Typ")

    def __init__(self, template_path):
        self.template_path = Path(template_path)
        self.template_root = ET.parse(self.template_path).getroot()
        self.templates = self._index_module_templates()

    def _index_module_templates(self):
        templates = {}

        for module in self.template_root.findall("hw:Module", NS):
            templates.setdefault(module.get("Type"), module)

        return templates

    @staticmethod
    def _clean_number(value):
        text = str(value).strip()

        try:
            number = float(text)
        except ValueError:
            return text

        return str(int(number)) if number.is_integer() else text

    @classmethod
    def _valid(cls, value):
        return str(value).strip().lower() not in cls.INVALID_VALUES

    @staticmethod
    def _project_ust(df):
        if "SPS-Nr." not in df.columns:
            raise ValueError(
                "Spalte 'SPS-Nr.' fehlt für die UST-Bezeichnung"
            )

        for value in df["SPS-Nr."]:
            text = str(value).strip()

            if text.lower() in HardwareGenerator.INVALID_VALUES:
                continue

            try:
                number = str(int(float(text))).zfill(4)
            except ValueError as exc:
                raise ValueError(
                    f"Ungültige SPS-Nr. für UST-Bezeichnung: {text}"
                ) from exc

            return f"UST{number}"

        raise ValueError(
            "Keine gültige SPS-Nr. für die UST-Bezeichnung gefunden"
        )

    def _clone_template(self, module_type, name):
        template = self.templates.get(module_type)

        if template is None:
            raise ValueError(
                f"Kein Modul vom Typ '{module_type}' "
                f"in {self.template_path} vorhanden"
            )

        module = deepcopy(template)
        module.set("Name", name)

        return module

    @staticmethod
    def _remove_children(module, names):
        for child in list(module):
            if child.tag.rsplit("}", 1)[-1] in names:
                module.remove(child)

    @staticmethod
    def _connection(
        module,
        connector,
        target_module,
        target_connector,
    ):
        return ET.SubElement(
            module,
            f"{{{HARDWARE_NAMESPACE}}}Connection",
            {
                "Connector": connector,
                "TargetModule": target_module,
                "TargetConnector": target_connector,
            },
        )

    @staticmethod
    def _set_parameter(module, parameter_id, value):
        """
        Setzt einen Modulparameter.

        Ist der Parameter bereits in der Vorlage vorhanden, wird dessen
        Wert überschrieben. Andernfalls wird ein neuer Parameter angelegt.
        Dadurch entstehen keine doppelten Parameter-IDs.
        """
        for child in module:
            if (
                child.tag.rsplit("}", 1)[-1] == "Parameter"
                and child.get("ID") == parameter_id
            ):
                child.set("Value", value)
                return child

        return ET.SubElement(
            module,
            f"{{{HARDWARE_NAMESPACE}}}Parameter",
            {
                "ID": parameter_id,
                "Value": value,
            },
        )

    def _support_module(
        self,
        module_type,
        name,
        previous_bus=None,
    ):
        module = self._clone_template(module_type, name)

        self._remove_children(
            module,
            {"Connection", "Parameter", "Group"},
        )

        if previous_bus is not None:
            target, connector = previous_bus

            self._connection(
                module,
                "X2X1",
                target,
                connector,
            )

        return module

    def _device_module(
        self,
        module_type,
        name,
        base_name,
        terminal_name,
    ):
        module = self._clone_template(module_type, name)

        self._remove_children(module, {"Connection"})

        # Vorhandene ChannelType-Parameter werden entfernt,
        # weil diese anhand der Datenpunktliste neu erzeugt werden.
        #
        # SensorType-Parameter werden nicht grundsätzlich entfernt.
        # Bei einem AT-Reservekanal wird nur der betreffende
        # SensorType-Parameter auf "off" gesetzt.
        for parameter in list(module):
            parameter_id = str(parameter.get("ID", ""))

            if (
                parameter.tag.rsplit("}", 1)[-1] == "Parameter"
                and parameter_id.startswith("ChannelType")
            ):
                module.remove(parameter)

        self._connection(
            module,
            "SS1",
            terminal_name,
            "SS",
        )

        self._connection(
            module,
            "SL",
            base_name,
            "SL1",
        )

        return module

    @staticmethod
    def _replace_ust_values(element, ust_name):
        for node in element.iter():
            for key, value in list(node.attrib.items()):
                value = re.sub(
                    "ust0061",
                    ust_name.lower(),
                    value,
                    flags=re.IGNORECASE,
                )

                if (
                    key == "Value"
                    and value.lower() == ust_name.lower()
                ):
                    if node.get("ID") == "ConfigurationID":
                        value = ust_name
                    else:
                        value = ust_name.lower()

                node.set(key, value)

    def _io_cards(self, df):
        required_columns = (
            *self.IO_COLUMNS,
            "IO-Nr",
            "Signal-art",
            "Datenpunkte(14)",
        )

        missing = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing:
            raise ValueError(
                "Fehlende Spalten für Hardwareerzeugung: "
                f"{', '.join(missing)}"
            )

        valid = df[
            df["Karte"].map(self._valid)
            & df["Rack"].map(self._valid)
            & df["Modul-Nr."].map(self._valid)
        ].copy()

        valid["_rack_sort"] = pd.to_numeric(
            valid["Rack"],
            errors="coerce",
        )

        valid["_module_sort"] = pd.to_numeric(
            valid["Modul-Nr."],
            errors="coerce",
        )

        valid = valid.sort_values(
            ["_rack_sort", "_module_sort", "Typ"],
            kind="stable",
        )

        return valid.groupby(
            list(self.IO_COLUMNS),
            sort=False,
            dropna=False,
        )

    def build_tree(self, df):
        ET.register_namespace("", HARDWARE_NAMESPACE)

        root = ET.Element(
            f"{{{HARDWARE_NAMESPACE}}}Hardware"
        )

        ust_name = self._project_ust(df)

        for module_type in ("OpcUa_any", "X20CP1685"):
            module = self._clone_template(
                module_type,
                self.templates[module_type].get("Name"),
            )

            self._replace_ust_values(module, ust_name)
            root.append(module)

        previous_bus = ("PLC1", "IF6")
        previous_rack = None
        sequence = 0

        for (
            rack,
            module_nr,
            card_type,
            io_type,
        ), rows in self._io_cards(df):

            rack_name = self._clean_number(rack)
            module_name = self._clean_number(module_nr)

            if (
                previous_rack is not None
                and rack_name != previous_rack
            ):
                transition = int(float(rack_name)) - 1

                bt_name = (
                    f"X20BT9100-KF{transition * 100 - 1}"
                )

                br_name = (
                    f"X20BR9300-KF{transition * 100}"
                )

                sequence += 1

                bt_base = f"X20BM11_HW{sequence}"
                bt_terminal = f"X20TB12_HW{sequence}"

                bt = self._device_module(
                    "X20BT9100",
                    bt_name,
                    bt_base,
                    bt_terminal,
                )

                root.extend(
                    [
                        bt,
                        self._support_module(
                            "X20BM11",
                            bt_base,
                            previous_bus,
                        ),
                        self._support_module(
                            "X20TB12",
                            bt_terminal,
                        ),
                    ]
                )

                sequence += 1

                br_base = f"X20BM01_HW{sequence}"
                br_terminal = f"X20TB12_HW{sequence}"

                br = self._device_module(
                    "X20BR9300",
                    br_name,
                    br_base,
                    br_terminal,
                )

                self._connection(
                    br,
                    "X2X1",
                    bt_name,
                    "X2X1",
                )

                root.extend(
                    [
                        br,
                        self._support_module(
                            "X20BM01",
                            br_base,
                        ),
                        self._support_module(
                            "X20TB12",
                            br_terminal,
                        ),
                    ]
                )

                previous_bus = (br_base, "X2X2")

            sequence += 1

            base_name = f"X20BM11_HW{sequence}"
            terminal_name = f"X20TB12_HW{sequence}"

            card_name = (
                f"{card_type}-{io_type}{module_name}"
            )

            card = self._device_module(
                card_type,
                card_name,
                base_name,
                terminal_name,
            )

            is_at_card = str(card_type).upper().startswith(
                "X20AT"
            )

            for _, row in rows.iterrows():
                io_number = self._clean_number(
                    row["IO-Nr"]
                ).zfill(2)

                datapoint_name = str(
                    row["Datenpunkte(14)"]
                ).strip().lower()

                signal_type = str(
                    row["Signal-art"]
                ).strip().lower()

                # Reservekanäle ausschließlich bei AT-Karten:
                # SensorTypeXX wird auf "off" gesetzt.
                if (
                    is_at_card
                    and "reserve" in datapoint_name
                ):
                    self._set_parameter(
                        card,
                        f"SensorType{io_number}",
                        "off",
                    )

                # Stromsignale verwenden weiterhin ChannelTypeXX.
                elif "ma" in signal_type:
                    self._set_parameter(
                        card,
                        f"ChannelType{io_number}",
                        "0 to 20mA",
                    )

            root.extend(
                [
                    card,
                    self._support_module(
                        "X20BM11",
                        base_name,
                        previous_bus,
                    ),
                    self._support_module(
                        "X20TB12",
                        terminal_name,
                    ),
                ]
            )

            previous_bus = (base_name, "X2X2")
            previous_rack = rack_name

        return ET.ElementTree(root)

    def write(self, df, output_path):
        tree = self.build_tree(df)

        ET.indent(tree, space="  ")

        xml = ET.tostring(
            tree.getroot(),
            encoding="unicode",
        )

        content = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<?AutomationStudio '
            'Version=4.12.2.93 FileVersion="4.9"?>\n'
            f"{xml}"
        )

        Path(output_path).write_text(
            content,
            encoding="utf-8",
        )