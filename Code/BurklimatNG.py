import os
from pathlib import Path
from JsonRules import JsonRules

class BurklimatNG:
    """
    Generiert NG‑Variablen anhand eines Regelwerks und eines DataFrames.
    """

    def __init__(self, rulepath,global_var):
        self.rules_engine = JsonRules(rulepath)
        self.datei_path = os.path.join(global_var, "Global.VAR")
    
    def var_global(self, df) -> str:
        """Erzeugt den kompletten VAR‑Abschnitt aus dem DataFrame."""
        with open(self.datei_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        lines .append("VAR")

        for _, row in df.iterrows():
            varname = str(row["Datenpunkte(14)"])
            if str(varname).lower() in ["reserve","","nan"]:
                continue
            self._var_based_on_HW_type(row, lines)
            self._var_based_on_burklimat_typ(row, lines)
        lines.append("END_VAR")

        return "\n".join(lines)
    
    @staticmethod
    def _append_unique_declaration(lines, declaration):
        variable_name = declaration.split(":", 1)[0].strip()
        if not any(
                line.split(":", 1)[0].strip() == variable_name
                for line in lines if ":" in line
        ):
            lines.append(declaration)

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
                    if prefix or suffix:
                        declaration = (
                            f"{prefix or ''}{name}{suffix or ''} : {datatype}; "
                            f"(*{VarText}*)"
                        )
                        self._append_unique_declaration(lines, declaration)
                    
                        
                    
        return lines
      
    def _var_based_on_burklimat_typ(self, row, lines) -> str:
        """
        Ergänzt weitere Zeilen je nach Burklimat‑Typ mit Template‑Strings.
        """
        method = "burklimat_global_var"
        rules_burklimat_type = self.rules_engine.get_rules_from_json(method)
                
        for datentyp in rules_burklimat_type:

            if self.rules_engine.conditions_fulfilled(method, datentyp, row, None):

                for action in self.rules_engine.get_actions(method, datentyp):

                    values = {
                        "VarName": str(row["Datenpunkte(14)"]),
                        "VarText": str(row["Klartext(maximal 42 Zeichen)"]),
                        "VarGruppe": str(row["Datenpunkte(14)"])[:7],
                        "VarUnit": str(row["Einheit"]),
                        "VarKomma": str(row["Komma-position"]),
                        "VarAktWert": str(row["AP/SWmin"])
                    }
                    template = action["template"].format(**values)                       
                    lines.append(template)
                    """if "STOE" in str(values.get("VarName", "")):
                        lines.append(f'M_{values.get("VarName")}')"""
                        
        return lines
                    
    def build_ng_datei(self, df, output_path):
        """Schreibt die generierten globalen Variablen in eine Datei."""
        Path(output_path).write_text(self.var_global(df), encoding="utf-8")
