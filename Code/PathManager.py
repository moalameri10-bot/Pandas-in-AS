import os 
import sys

from JsonRules import JsonRules

class PathManager:
    """
    Baut Dateisystempfade aus JSON‑Regeln zusammen.  Die Regeln enthalten
    platzhalter und können rekursive Referenzen auf andere Regeln haben.
    """

    def __init__(self):
        self.base_dir = None
        self.project_dir = None
        # JSON-Regeln laden
        self.rules_engine = JsonRules()
        self.rules = None
        # Cache für Performance (Token + Platzhalter → Pfad)
        self._cache = {}

    def _build_base(self):
        """Basisverzeichnis bestimmen (Script oder gebündelte exe)."""
        if getattr(sys, 'frozen', False):
            # Wenn als .exe kompiliert
            self.base_dir = os.path.dirname(sys.executable)
        else:
            # Wenn als Skript ausgefuehrt
            self.base_dir = os.path.dirname(os.path.abspath(__file__))
    
    def build_projekt(self):
        """Projektverzeichnis aus dem Basisverzeichnis ermitteln."""
        self._build_base()
        self.project_dir = os.path.dirname(self.base_dir)
    
    def _resolve_token(self, token: str, placeholders: dict) -> str:
        
        """Ersetzt JSON‑Token rekursiv:
        * "project_dir" → das ermittelte Projektverzeichnis
        * Platzhalter aus `placeholders`
        * Referenzen auf andere Regeln (rekursiver Aufruf)
        * sonst: gibt den Literalwert zurück
        """

        if token == "project_dir":
            return self.project_dir

        if token in placeholders:
            return placeholders[token]

        if token in self.rules:
            return self._build_single(token, placeholders)

        return token

    def _build_single(self, key, placeholders) -> str:
        """Einzelne Regel auswerten und den zusammengesetzten Pfad zurückgeben."""
        cache_key = (key, tuple(sorted(placeholders.items())))

        if cache_key in self._cache:
            return self._cache[cache_key]

        tokens = self.rules[key]

        resolved_parts = [
            self._resolve_token(tok, placeholders)
            for tok in tokens
        ]

        path = os.path.join(*resolved_parts)

        self._cache[cache_key] = path

        return path

    def build(self, key: str = None, create_missing: bool = True, loop=True, **placeholders) -> dict:
        """
        Baut sämtliche (oder eine einzelne) Pfadrege(n) und gibt ein
        Dictionary zurück.
        `loop` steuert, welche Sonderfälle ausgelassen werden – siehe
        code.
        """
        rules_path = os.path.join(self.project_dir, "Rules")
        self.rules = self.rules_engine.get_rules_from_json("pfade", rules_path)      

        result = {}

        keys_to_build = [key] if key else list(self.rules.keys())
        sonder_fall = {"anlagen_ordner" , "ld_path" , "IEC_path" , "Var_path"}
        for rule_key in keys_to_build:

            if rule_key not in self.rules:
                raise KeyError(f"Pfadregel '{rule_key}' nicht gefunden")
            
            if loop:
                if rule_key in sonder_fall:
                    continue
            else:
                if rule_key not in sonder_fall:
                    continue
            path = self._build_single(rule_key, placeholders)        
            # Prüfen, ob Pfad existiert, ggf. erstellen
            _, ext = os.path.splitext(path)
            if create_missing and not os.path.exists(path) and ext == "":
                os.makedirs(path, exist_ok=True)

            result[rule_key] = path
        return result

    def build_and_create(self, key: str, **placeholders) -> str:
        """
        Baut einen Pfad und erstellt das Verzeichnis automatisch; gibt
        den absoluten Pfad zurück.
        """
        if key not in self.rules:
            raise KeyError(f"Pfad-Key '{key}' existiert nicht in JSON")
        path = self._build_single(key, placeholders)
        os.makedirs(path, exist_ok=True)
        return path
