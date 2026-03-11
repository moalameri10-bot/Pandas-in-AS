import os
import json
from typing import Any, Optional

class JsonRules:
    """
    Läd und verwaltet Regeln aus JSON‑Dateien.  Unterstützt
    die Umwandlung von 'lambda ...'‑Strings in ausführbare Funktionen.
    """

    def __init__(self, folder=""):
        self.folder = folder
    
    def load_rule_for_method(self, method, folder="") -> Any:
        """Lädt die Datei <method>.json und konvertiert Lambdas."""
        if folder == "":
            folder = self.folder
        path = os.path.join(folder, f"{method}.json")

        with open(path, "r", encoding="utf-8") as f:
            rules = json.load(f)

        return self._convert_lambda_strings(rules)

    def _convert_lambda_strings(self, obj):
        """
        Wandelt rekursiv alle 'lambda ...'‑Strings in echte Funktionen um.
        """
        if isinstance(obj, dict):
            return {k: self._convert_lambda_strings(v) for k, v in obj.items()}

        if isinstance(obj, list):
            return [self._convert_lambda_strings(v) for v in obj]

        if isinstance(obj, str) and obj.strip().startswith("lambda"):
            return eval(obj)

        return obj

    def get_rules_from_json(self, method, folder="") -> Any:
        rules = self.load_rule_for_method(method, folder)
        return rules  

    def get_configuration(self, method, datentyp) -> Optional[Any]:
        """
        Liefert die Konfiguration für einen bestimmten `datentyp`
        (oder None, falls nicht vorhanden).
        """
        rules = self.get_rules_from_json(method)

        if rules is None:
            return None

        return rules.get(datentyp)

    def conditions_fulfilled(self, method, datentyp, row, dp_set) -> bool:
        """
        Prüft alle in der Konfiguration definierten Bedingungen
        (invoke ggf. mit row und dp_set).
        """
        cfg = self.get_configuration(method, datentyp)
        if cfg is None:
            return False

        conditions = cfg.get("conditions", [])
        return all(fn(row, dp_set) if fn.__code__.co_argcount == 2 else fn(row)
                    for fn in conditions)

    def get_actions(self, method, datentyp) -> list:
        cfg = self.get_configuration(method, datentyp)
        if cfg is None:
            return []

        return cfg.get("actions", [])

    def get_else_actions(self, method, datentyp) -> list:
        cfg = self.get_configuration(method, datentyp)
        if cfg is None:
            return []

        return cfg.get("else_actions", [])
