import json
import textwrap
import os

class SastcGenerator:
    """
    Erzeugt aus einer Menge von Datensätzen ST‑ und VAR‑Code (SASTC).
    Nutzt ein JSON‑Template als Ausgangspunkt.
    """

    def __init__(self, st_templates_pfad, anzahl_anlagen):
        self.anzahl_anlagen = anzahl_anlagen
        datei_path = os.path.join(st_templates_pfad, "st_templates.json")
        with open(datei_path, "r", encoding="utf-8") as f:
            self.st_templates = json.load(f)
        self.gruppen_name = ""
        self.zaehler = 0

    def _build_sammel(self, datenpunkt) -> str:
        """Hilfsformatierer für Sammelstörung‑Variable."""
        sammel = "M_" + datenpunkt
        return sammel

    def _set_gruppen_name(self, gruppen_name):
        self.gruppen_name = gruppen_name

    def _get_if_alarme(self, klartext, datenpunkt) -> str:
        """Baut eine IF‑Anweisung für Alarmzähler."""
        return "IF "+datenpunkt+".AlMk THEN Errors_"+self.gruppen_name+" := Errors_"+self.gruppen_name+" + 1; END_IF; (*"+klartext+"*)"

    def set_st_lines(self):
        erors = "Errors_"+ self.gruppen_name + ":=0"
        self.st_templates["st_lines"].append(f"{erors};")

    def set_st_lines_1(self, erweiterung):
        self.st_templates["st_lines_1"].append(erweiterung)

    def set_st_lines_2(self):
        if self.zaehler == self.anzahl_anlagen-1: 
            self.st_templates["st_lines_2"].append(f"Errors_{self.gruppen_name} ;")
        else:
            self.st_templates["st_lines_2"].append(f"Errors_{self.gruppen_name} +")
        self.zaehler = self.zaehler + 1

    def set_st_lines_4(self, datenpunkt):
        sammel = self._build_sammel(datenpunkt)
        frg_des_Aus = sammel+" := (Errors_"+self.gruppen_name+" > 0);"
        self.st_templates["st_lines_4"].append(frg_des_Aus)

    def set_st_lines_5(self, datenpunkt):
        sammel = self._build_sammel(datenpunkt)
        if "NSx" in datenpunkt:
            self.st_templates["st_lines_5"].insert(0,sammel+ " :=")

        else:
            if self.zaehler == self.anzahl_anlagen:
                self.st_templates["st_lines_5"].append(sammel+ ";")
            else:
                self.st_templates["st_lines_5"].append(sammel+ " OR")

    def set_st_var_line(self):
        self.st_templates["st_var_line"].append(f"Errors_{self.gruppen_name} : INT;")

    def set_l_l1_l2_vl(self,gruppen_name):
        self._set_gruppen_name(gruppen_name)
        self.set_st_lines()
        self.set_st_lines_1(f"\n(* Störmeldungen {self.gruppen_name} *)")
        self.set_st_var_line()
        self.set_st_lines_2()

    def set_l1_l4_l5(self, zeile):
        """
        Aus einer DataFrame‑Zeile die passenden ST‑Zeilen (L, L1, L4, L5)
        generieren; Abhängigkeiten von `Datentyp` und `Datenpunkte`.
        """
        datentyp = zeile["Datentyp"]  
        datenpunkt = zeile["Datenpunkte(14)"]
        klartext = zeile["Klartext(maximal 42 Zeichen)"]

        if "BkAl" in datentyp and "STOE" not in datenpunkt:
            self.set_st_lines_1(self._get_if_alarme(klartext, datenpunkt))

        elif "BkAl" in datentyp and "STOE" in datenpunkt:
            self.set_st_lines_4(datenpunkt)
            self.set_st_lines_5(datenpunkt)
       
    def _block_to_string(self, block) -> str:
        """Konvertiert beliebige Blockstrukturen (Liste/String) in einen
        flachen String, Zeilenumbrüche werden erhalten."""
        if block is None:
            return ""
        if isinstance(block, str):
            return block
        if isinstance(block, (list, tuple)):
            out_lines = []
            for item in block:
                if isinstance(item, str) and '\n' in item:
                    out_lines.extend(item.splitlines())
                else:
                    out_lines.append(str(item))
            return "\n".join(out_lines)
        return str(block)
    
    def _build_st_content(self):
        """Erstellt den kompletten ST‑Programmtext aus den gespeicherten
        Template‑Blöcken."""
        header_text = self._block_to_string(self.st_templates["st_header"]).rstrip()
        self.st_templates["st_lines_5"].append("*)")
        blocks = [self.st_templates["st_lines"], self.st_templates["st_lines_1"], self.st_templates["st_lines_2"], self.st_templates["st_content"],
                   self.st_templates["st_lines_4"], self.st_templates["st_lines_5"]]

        parts = [header_text]
        for block in blocks:
            block_text = self._block_to_string(block).rstrip()
            if block_text:
                parts.append(textwrap.indent(block_text, "    "))
        parts.append("END_PROGRAM")

        st_code = "\n\n".join(parts)
        return st_code
    
    def _build_var_content(self):
        """Erstellt den VAR‑Abschnitt aus den Template‑Blöcken."""
        header_var_text = self._block_to_string(self.st_templates["st_var_header"]).rstrip()
        parts = [header_var_text]
        parts.append(self._block_to_string(self.st_templates["st_standart_var"]))

        block_text = self._block_to_string(self.st_templates["st_var_line"]).rstrip()
        if block_text:
            parts.append(textwrap.indent(block_text, "    "))
        parts.append("END_VAR")

        var_code = "\n\n".join(parts)
        return var_code
     
    def build_sast_dateien(self, var_pfad, st_pfad, objekt, package):
        """Schreibt den generierten Text in Dateien und fügt ihn dem
        `package`‑XML hinzu."""
        st_content = self._build_st_content()
        var_content = self._build_var_content()

        package.build_subelement(objekt, "ST", st_content)
        package.build_subelement(objekt, "var", var_content)

        with open(var_pfad, "w", encoding="utf-8") as f:
            f.write(var_content)

        with open(st_pfad, "w", encoding="utf-8") as f:
            f.write(st_content)
