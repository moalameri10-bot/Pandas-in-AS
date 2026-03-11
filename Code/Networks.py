from XmlVerarbeitung import XMLVerarbeitung

class Networks(XMLVerarbeitung):
    """
    Einfache Erweiterung von XMLVerarbeitung zum Erzeugen des
    obersten <networks>‑Elements, das von den Netzwerkgeneratoren
    befüllt wird.
    """

    def __init__(self):
        super().__init__()
    
    def set_networks(self):
        """Initialisiert das Root‑Element und das Tree‑Objekt."""
        self._reset_element()
        self.build_element("networks", {
                "xmlns:dt": "urn:schemas-microsoft-com:datatypes",
                "maxcolumn": "0"
            })
        self.build_treeelement()
        
    def get_networks(self) -> str:
        """Gibt die serialisierte XML‑Darstellung zurück."""
        return self.convert_xml_to_string()