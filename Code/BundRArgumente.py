from ExcelDataFrame import ExcelDataFrame
from JsonRules import JsonRules
import re
class BundRArgumente(ExcelDataFrame):
    """
    Hilfsklasse zur Berechnung und Zusammenstellung der Argumente,
    die später an die Netzwerkgenerator‑Funktionen (create_…_Network)
    übergeben werden.

    Sie arbeitet zeilenweise auf einem DataFrame mit Software‑Datenpunkten
    und füllt das Dictionary `current_args` mit den benötigten Werten.
    Außerdem bietet sie verschiedene kleine Utility‑Methoden, die im
    Pipeline‑Prozess von `BundRLD` verwendet werden.
    """

    def __init__(self, rulepath):
        # Regeln für verschiedene Prüfungen laden
        self.rules_engine = JsonRules(rulepath)
        # Dictionary, das pro Zeile neu gefüllt wird
        self.current_args = {}
        # Zähler zur Ermittlung des Rack‑Flags
        self.typ_counter = {}
        self.counter_reset = [None]    # Wert, bei dessen Änderung die Zähler zurückgesetzt werden
        # zuletzt verarbeiteter IO‑Typ
        self.typ = None


    def _prepare_sollwerte(self, zeile):
        """
        Liest die Sollwert‑Spalten aus der Excel‑zeile aus und nimmt
        ggf. eine Komma‑Position‑Berechnung vor.

        Die drei Schlüssel `swmin`, `swmax` und die umgerechneten Werte
        `swmin_neu`/`swmax_neu` werden in `current_args` gespeichert.
        """
        swmin = zeile.get("AP/SWmin", 0)
        swmax = zeile.get("AP/SWmax", 0)
        komma = zeile.get("Komma-position", None)

        def is_missing(value):
            return self.check_if_empty(value) or str(value).strip().lower() in (
                "", "nan"
            )

        def prepare_limit(value, factor=None):
            if is_missing(value):
                return "BITTE_BESCHALTEN"
            if factor is None:
                return value
            try:
                return str(int(float(value)) * factor)
            except (TypeError, ValueError):
                return "BITTE_BESCHALTEN"

        # wenn kein gültiges Komma angegeben ist, bleibt alles wie es ist
        if self.check_if_empty(komma) or komma in [None, ""] or float(komma or 0) == 0:
            swmin_neu = prepare_limit(swmin)
            swmax_neu = prepare_limit(swmax)
        else:
            komma_int = int(float(komma))
            faktor = 10 ** komma_int
            swmin_neu = prepare_limit(swmin, faktor)
            swmax_neu = prepare_limit(swmax, faktor)

        self.current_args["swmin"] = swmin
        self.current_args["swmax"] = swmax
        self.current_args["swmin_neu"] = swmin_neu
        self.current_args["swmax_neu"] = swmax_neu

    def _specify_signal_type(self, current_datentyp, zeile) -> str:
        """
        Bestimmt anhand des Textes in der Spalte *Signal-art* und des
        (ggf. angepassten) swmin‑Werts einen `signal_art_typ`.
        Bei bestimmten Kombinationen wird außerdem der Datentyp von
        BkAp nach BkApOhDB umgebogen.

        Der ermittelte `signal_art_typ` und ggf. der veränderte Datentyp
        werden in `current_args` bzw. als Rückgabewert abgelegt.
        """
        datentyp = current_datentyp
        signal_text = zeile["Signal-art"]
        swmin = self.current_args["swmin"]

        signal_art_typ = 0
        if self.check_if_empty(signal_text):
            signal_text = ""
        else:
            signal_text = str(signal_text)

        if  re.search(r"\bPT\s*-?\s*1000?\b", str(signal_text), re.IGNORECASE):
            signal_art_typ = 0
        elif re.search(r"\b0\s*[-–—]\s*(?:10|20)(?!\d)", str(signal_text)):
            if self.check_if_empty(swmin) or str(swmin).strip().lower() in ["", "0", "nan"]:
                signal_art_typ = 1
            else:
                signal_art_typ = 2
        elif re.search(r"\b(?:2\s*[-–—]\s*10|4\s*[-–—]\s*20)(?!\d)", str(signal_text)):
            signal_art_typ = 3

        # Sonderregel: BkAp mit 0‑10/0‑20 und definiertem swmin → OhDB
        #if signal_art_typ in (1, 2) and datentyp == "BkAp":
        #    datentyp = "BkApOhDB"

        self.current_args["signal_art_typ"] = int(signal_art_typ)
        #return datentyp

    def _build_block_comment(self, current_datentyp, zeile, klartext):
        """
        Erzeugt den ausführlichen Kommentar (`klarterxtganz`), der später
        im Ladder‑Netzwerk verwendet wird. Bei BkZl wird der Original‑
        Klartext übernommen, andernfalls werden IO‑Typ, Modul‑ und IO‑Nr.
        angehängt.
        """
        if current_datentyp == "BkZl":
            self.current_args["klarterxtganz"] = str(klartext)
        else:
            def format_io_number(value):
                text = str(value).strip()
                try:
                    number = float(text)
                except (TypeError, ValueError):
                    return text
                return str(int(number)) if number.is_integer() else text

            io_typ = zeile["Typ"]
            modul_nr = format_io_number(zeile["Modul-Nr."])
            io_nr = format_io_number(zeile["IO-Nr"])
            self.current_args["klarterxtganz"] = f"{klartext} - {io_typ}{modul_nr}/{io_nr}"

    def _build_rmv_und_lfz(self, klartext):
        
        """Bestimmt anhand von Stichworten im Klartext die Konstanten für
        RMV/LFZ. Die Regeln stehen in `baustein_kommentar.json` und
        können auch Sub‑Keywords enthalten.
        """
        def normalize(text):
            return str(text).strip().lower().replace(" ", "")

        klartext_clean = normalize(klartext)
        rules = self.rules_engine.load_rule_for_method("baustein_kommentar")

        for rule in rules:
            if any(normalize(k) in klartext_clean for k in rule["keywords"]):
                if "sub_keywords" in rule and any(
                        normalize(k) in klartext_clean for k in rule["sub_keywords"]
                    ):
                    self.current_args["constantelfz"] = rule["lfz_sub"]
                    self.current_args["constantermv"] = rule["rmv_sub"]
                else:
                    self.current_args["constantelfz"] = rule["lfz"]
                    self.current_args["constantermv"] = rule["rmv"]
                break

    def _build_typ_flag(self, zeile) -> str:
        """
        Erzeugt das `typ_flag`, das innerhalb einer Anlage pro IO‑Typ
        nur beim ersten Auftreten gesetzt wird. Der Zähler wird pro Typ
        inkrementiert, um z.B. `AI_Rack1`, `DO_Rack2` zu liefern.
        """
        typ = str(zeile["Typ"])
        counter_reset = str(zeile['Datenpunkte(14)'])[:7]  # z.B. "Anlage1" aus "Anlage1_DP1"

        if counter_reset not in self.counter_reset:
           self.counter_reset.append(counter_reset)
           self.typ = None 
           for key in self.typ_counter.keys():
                self.typ_counter[key] = 0 
            

        if typ != self.typ:
            self.typ_counter[typ] = self.typ_counter.get(typ, 0) + 1
            typ_flag = f"{typ}_flag_{self.typ_counter[typ]}"
        else:
            typ_flag = ""
       
        
        self.typ = typ
        self.current_args["typ_flag"] = typ_flag
        return typ_flag

    def _check_specific_type(self, current_datentyp, zeile, dp_set) -> str:
       
        """
        Führt die Regelprüfung aus der JSON‑Datei
        `ueberpruefung_spezifische_typ.json` durch. Die Regeln können
        Flags in `current_args` setzen und/oder den Datentyp ändern.
        """
        method = "ueberpruefung_spezifische_typ"
        rules = self.rules_engine.get_rules_from_json(method)
        resolved_datentyp = current_datentyp
        for regelname in rules:
            cfg = self.rules_engine.get_configuration(method, regelname)
            if not cfg:
                continue

            erfüllt = self.rules_engine.conditions_fulfilled(
                method, regelname, zeile, dp_set
            )
            actions = self.rules_engine.get_actions(method, regelname)
            else_actions = self.rules_engine.get_else_actions(method, regelname)
            aktionsliste = actions if erfüllt else else_actions

            for action in aktionsliste or []:
                # zusätzliche Flags setzen
                if "set" in action:
                    self.current_args.update(action["set"])
                # Datentyp anpassen
                if "modify_datentyp" in action:
                    type_mapping = action["modify_datentyp"]
                    if resolved_datentyp in type_mapping:
                       resolved_datentyp = type_mapping[resolved_datentyp]
        return resolved_datentyp
    def build_arguments(
        self,
        zeile,
        current_datentyp,
        klartext,
        dp_set
    ) -> str:
        """
        Berechnet die Argumente für genau eine Excel-Zeile.
        Zeilenabhängige Werte werden vorher zurückgesetzt.
        """

        # Werte der vorherigen Excel-Zeile löschen
        self.current_args = {
            "signal_art_typ": 0,
            "swmin": 0,
            "swmax": 0,
            "swmin_neu": 0,
            "swmax_neu": 0,
            "klarterxtganz": "",
            "klappe_art": "",
            "bm": 0,
            "rmv": 0,
            "ist_wert": 0,
            "sm_almk": 0,
            "typ_flag": "",
            "constantermv": "BITTE BESCHALTEN",
            "constantelfz": "BITTE BESCHALTEN",
        }

        self._prepare_sollwerte(zeile)
        self._specify_signal_type(current_datentyp, zeile)
        self._build_block_comment(current_datentyp, zeile, klartext)
        self._build_rmv_und_lfz(klartext)
        self._build_typ_flag(zeile)

        return self._check_specific_type(
            current_datentyp,
            zeile,
            dp_set
        )
    """def build_arguments(self, zeile, current_datentyp, klartext, dp_set) -> str:
        ""
        Zentrale Pipeline: führt alle vorbereitenden Schritte aus und
        gibt – falls durch Regeln modifiziert – einen ggf. neuen
        Datentyp zurück.

        Die Rückgabe wird in BundRLD erneut ausgewertet.
        ""
        self._prepare_sollwerte(zeile)
        self._specify_signal_type(current_datentyp, zeile)
        self._build_block_comment(current_datentyp, zeile, klartext)
        self._build_rmv_und_lfz(klartext)
        self._build_typ_flag(zeile)
        return self._check_specific_type(current_datentyp, zeile, dp_set)"""
