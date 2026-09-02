import os
from pathlib import Path
from collections import OrderedDict
from JsonRules import JsonRules

class BurklimatNG:
    """
    Generiert NG‑Variablen anhand eines Regelwerks und eines DataFrames.
    """

    def __init__(self, rulepath,global_var):
        self.rules_engine = JsonRules(rulepath)
        self.datei_path = os.path.join(global_var, "Global.VAR")
    
    def var_global(self, df) -> str:
        """Erzeugt für jede Anlage einen eigenen globalen VAR-Abschnitt."""
        with open(self.datei_path, "r", encoding="utf-8") as f:
            basis = f.read().rstrip()

        anlagen = OrderedDict()

        for _, row in df.iterrows():
            varname = str(row["Datenpunkte(14)"]).strip()
            if varname.lower() in ["reserve", "", "nan", "muss"]:
                continue

            anlagen_name = varname[:7]
            lines = anlagen.setdefault(anlagen_name, [])
            self._var_based_on_HW_type(row, lines)
            self._var_based_on_burklimat_typ(row, lines)

        blocks = []
        if basis:
            blocks.append(basis)

        for anlagen_name, lines in anlagen.items():
            if not lines:
                continue
            blocks.append(
                f"VAR (* Anlage {anlagen_name} *)\n"
                + "\n".join(lines)
                + "\nEND_VAR"
            )

        return "\n\n".join(blocks)
    
    def _var_based_on_HW_type(self, row, lines) -> str:
        """
        Fügt Deklarationen basierend auf der Hardware‑Kategorie hinzu.
        """
        method = "hw_global_var"
        rules_HW_type = self.rules_engine.get_rules_from_json(method)
        
        for datentyp in rules_HW_type:

            if self.rules_engine.conditions_fulfilled(method, datentyp, row, None):
                """if (datentyp in ["BkAp"])  :
                                        lines.append(f"{name}_Wert : INT; (*{VarText}*)")
                elif (datentyp in ["BkAl"]):
                                        lines.append(f"{name}_AlMk : BOOL; (*{VarText}*)")"""
                for action in self.rules_engine.get_actions(method, datentyp):
                    prefix = action.get("prefix")
                    suffix = action.get("suffix")
                    datatype = action["datatype"]
                    VarText = row["Klartext(maximal 42 Zeichen)"]
                    datentyp = row["Datentyp"]
                    name = row["Datenpunkte(14)"]
                    if prefix:
                        lines.append(f"{prefix}{name} : {datatype}; (*{VarText}*)")
                    elif suffix:
                        lines.append(f"{name}{suffix} : {datatype}; (*{VarText}*)")
                    
                        
                    
        return lines

    def skaliere_wert(self,wert, komma):
        wert = str(wert).strip()

        if not wert:
            return "0"

        return str(round(float(wert.replace(",", ".")) * 10**komma)) 
    def _var_based_on_burklimat_typ(self, row, lines) -> str:
        """
        Ergänzt weitere Zeilen je nach Burklimat‑Typ mit Template‑Strings.
        """
        method = "burklimat_global_var"
        rules_burklimat_type = self.rules_engine.get_rules_from_json(method)
                
        for datentyp in rules_burklimat_type:

            if self.rules_engine.conditions_fulfilled(method, datentyp, row, None):

                for action in self.rules_engine.get_actions(method, datentyp):
                    komma_raw = str(row["Komma-position"]).strip()
                    komma = int(float(komma_raw.replace(",", "."))) if komma_raw else 0
                    values = {
                        "VarName": str(row["Datenpunkte(14)"]),
                        "VarText": str(row["Klartext(maximal 42 Zeichen)"]),
                        "VarGruppe": str(row["Datenpunkte(14)"])[:7],
                        "VarUnit": str(row["Einheit"]),
                        "VarKomma": str(komma),
                        "VarAktWertmin": self.skaliere_wert(row["AP/SWmin"], komma),
                        "VarAktWertmax": self.skaliere_wert(row["AP/SWmax"], komma),
                        "VarSwaut": self.skaliere_wert(row["SWaut"], komma),
                        "VarBAmax": str(row["BAmax"]),
                    }
                    template = action["template"].format(**values)                       
                    lines.append(template)
                    """if "STOE" in str(values.get("VarName", "")):
                        lines.append(f'M_{values.get("VarName")}')"""
                        
        return lines
                    
    def build_ng_datei(self, df, output_path):
        """Schreibt die generierten globalen Variablen in eine Datei."""
        Path(output_path).write_text(self.var_global(df), encoding="utf-8")
