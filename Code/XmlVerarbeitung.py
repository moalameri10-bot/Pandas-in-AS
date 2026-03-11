import xml.etree.ElementTree as ET

class XMLVerarbeitung:
    """
    Hilfsklasse zum Erzeugen und Manipulieren eines einfachen
    XML‑Baums mittels xml.etree.ElementTree.

    Die Klasse hält intern drei Zustände:
    * element        – das aktuelle Wurzelelement
    * treeelement    – das ElementTree‑Objekt
    * xml_string     – serialisierte Darstellung
    """

    def __init__(self, root_name=None, root_attrib=None):
        """
        Optional kann gleich beim Erzeugen ein Wurzelknoten angelegt
        werden (root_name + root_attrib).
        """
        self._reset_element()

        if root_name:
            self.build_element(root_name, root_attrib or {})

    def _reset_element(self):
        # interne Zustände zurücksetzen
        self.element = None
        self.treeelement = None
        self.xml_string = None

    def build_element(self, elem_name, elem_dict=None):
        """Erstellt ein neues Wurzelelement mit Name und optionalen Attributen."""
        self.element = ET.Element(elem_name, elem_dict or {})

    def build_subelement(self, parent, subelem_name, text=None, attrib=None) -> ET.Element:
        """
        Fügt unter `parent` ein neues Sub‑Element hinzu.
        Gibt das erzeugte Element zurück, damit weitere Unterelemente
        gebaut werden können.
        """
        sub = ET.SubElement(parent, subelem_name, attrib or {})
        if text:
            sub.text = str(text)
        return sub

    def add_subelements_recursive(self, parent, structure):
        """
        Rekursiv durch eine verschachtelte Python‑Struktur (dict/list)
        iterieren und die entsprechenden Unterelemente an `parent`
        anhängen. Nicht‑iterierbare Werte werden als Text gesetzt.
        """

        if isinstance(structure, dict):
            for key, value in structure.items():
                sub = self.build_subelement(parent, key)
                if isinstance(value, (dict, list)):
                    self.add_subelements_recursive(sub, value)
                else:
                    sub.text = str(value)

        elif isinstance(structure, list):
            for item in structure:
                if isinstance(item, (dict, list)):
                    self.add_subelements_recursive(parent, item)
                else:
                    sub = self.build_subelement(parent, "item", text=item)

        else:
            parent.text = str(structure)

    def build_treeelement(self):
        """Erzeugt aus dem aktuellen `element` ein ElementTree‑Objekt."""
        if self.element is None:
            raise ValueError("Kein Root-Element vorhanden")
        self.treeelement = ET.ElementTree(self.element)

    def convert_xml_to_string(self, encoding="utf-8") -> str:
        """Gibt den XML‑Baum als String zurück (erstellt bei Bedarf das Treeobjekt)."""
        if self.treeelement is None:
            self.build_treeelement()
        self.xml_string = ET.tostring(self.treeelement.getroot(), encoding=encoding).decode(encoding)
        return self.xml_string

    def write_tree(self, file_name):
        """Schreibt den aktuellen Baum in eine Datei."""
        self.treeelement.write(file_name, encoding="utf-8")

