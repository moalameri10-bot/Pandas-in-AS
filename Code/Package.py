from XmlVerarbeitung import XMLVerarbeitung

class Package(XMLVerarbeitung):
    """
    Spezialisiert XMLVerarbeitung zum Erzeugen eines AutomationStudio‑Package.
    """

    def __init__(self):
        super().__init__()

    def set_package(self):
        """Startet das Package‑Dokument und legt den <Objects>‑Knoten an."""
        self.build_element("Package", {"xmlns":"http://br-automation.co.at/AS/Package"})
        self.build_treeelement()
        self.objekts = self.build_subelement(self.element, "Objects")
        
    def set_objekt_element(self, gruppen_name):
        """Fügt dem Package ein neues <Object>‑Element hinzu."""
        self.objekt = self.build_subelement(
            self.objekts, "Object",
            text=gruppen_name, attrib={"Type": "Program", "Language": "IEC"}
        )
        
    def get_package(self) -> str:
        """Liefer den XML‑String des aktuellen Packages."""
        return self.convert_xml_to_string()
    
    def build_package(self, pfad):
        """Schreibt das Package inklusive XML‑Header in eine Datei."""
        with open(pfad, "w") as f:
            f.write('<?xml version="1.0" encoding="utf-8"?>\n'
                    '<?AutomationStudio FileVersion="4.9"?>\n'
                    f"{self.get_package()}")