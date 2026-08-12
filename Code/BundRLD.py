import pandas as pd 
import logging

#abhängigkeit Klassen importieren 
from BundRArgumente import BundRArgumente
from SoftwareDatenPunkte import SoftwaredatenpunktErzeuger
from  NetzWerke import create_default_registry, NetworkType

class BundRLD(SoftwaredatenpunktErzeuger):
    """
    Erweitert den SoftwaredatenpunktErzeuger um Logik zur Erzeugung von
    Leitweg‑/Ladderdiagramm‑Netzwerken (LD) für Bündel‑Rückleitungen.
    """

    # Klassen-Konstante: Datentypen, bei denen LD generiert wird
    BR_TYPEN = ['BkAl', 'BkAp', 'BkBp', 'BkSb', 'BkSbKl', 'BkSgSt', 'BkZl' ,'BkSw' , 'BkBa']
    
    def __init__(self, excel_path, rulepath, df_ref_path, df_allgemein_path, element):
        self.logger = logging.getLogger(self.__class__.__name__)

        super().__init__(excel_path, rulepath)
        self.registry = create_default_registry()
        self.argumente = BundRArgumente(rulepath)
        self.df = self.build_dataframe_with_sw_data_points(df_ref_path, df_allgemein_path)
        self.zeile = None
        self.current_datentyp: None       
        self.klartext = None
        self.group_dp_set = set()
        self._set_current_args_back(element)
    
    def _set_current_args_back(self, element):
        # Initialisiert das Argument‑Dictionary, das an die Netzwerkgeneratoren
        # weitergegeben wird.
        self.current_args = {
            "klarterxtganz": "",
            "datenpunkt": "",
            "networks": element,
            "signal_art_typ": 0,
            "swmin_neu": 0,
            "swmax_neu": 0,
            "klappe_art": "",
            "bm": 0,
            "rmv": 0,
            "ist_wert": 0,
            "sm_almk": 0,
            "typ_flag": [],
            "constantermv": "BITTE BESCHALTEN",
            "constantelfz": "BITTE BESCHALTEN",
        }
    
    def _set_datentyp(self, new_type: NetworkType | str):
        """Aktualisiert den aktuellen Datentyp, akzeptiert Enum oder String."""
        if isinstance(new_type, NetworkType):
            self.datentyp = new_type
            self.logger.debug("Datentyp ist gesetzt")
            return

        if isinstance(new_type, str):
            try:
                self.datentyp = NetworkType(new_type)
                self.logger.debug("Datentyp ist gesetzt")
                return
            except ValueError as e:
                raise ValueError(f"Ungültiger Datentyp: {new_type}") from e

        raise TypeError("Datentyp muss NetworkType oder String sein")
                
    def _update_row(self, zeile):
        """Kopiert relevante Werte aus einer DF‑Zeile in interne Felder."""
        self.zeile = zeile
        self._set_datentyp(zeile["Datentyp"])
        self.current_datentyp = zeile["Datentyp"]
        self.klartext = zeile["Klartext(maximal 42 Zeichen)"]
        self.current_args["datenpunkt"] = zeile["Datenpunkte(14)"]
        self.logger.debug("Zeile geupdatet")
            
    def _call_KOP_function(self):
        """Ruft die dem Datentyp zugeordnete Netzwerkgenerator‑Funktion auf."""
        self.registry.execute(self.datentyp, **self.current_args)
        self.logger.debug("funktionen aufgerufen")
    
    def _prepare_groups(self, gruppe):
        """Vorverarbeitung eines Gruppen‑DataFrames."""
        self.logger.debug("prepare groups fängt an")
        
        if gruppe is None or gruppe.empty:
            raise ValueError("DataFrame ist leer oder nicht geladen")
    
        # --- BkZl ans Ende verschieben ---
        if "Datentyp" in gruppe.columns:
            gruppe = gruppe.sort_values(
                by="Datentyp",
                key=lambda col: col == "BkZl"
            )
            
        self.gruppe = gruppe   
        self.logger.debug("prepare groups beendet")

    def _build_group_name(self, name: str) -> str:
        """Transformiert den Anzeigenamen in einen safe Gruppen­namen."""
        if name in ["Reserve", "nan", "MUSS"]:
            return ""
        return name.replace(" ", "_")

    def build_groups(self, name) -> str:
        """Sortiert und bereitet eine Gruppe vor; gibt den Gruppennamen zurück."""
        gruppe = self.gruppen.get_group(name) # type: ignore
        gruppe =self.sort_ascending(by=["Modul-Nr.", "IO-Nr"], df=gruppe)
        gruppen_name = self._build_group_name(name)
        self._prepare_groups(gruppe)
        self.group_dp_set = set(gruppe["Datenpunkte(14)"].astype(str))
        self.logger.debug("groups are build")
        return gruppen_name

    @staticmethod
    def is_global_only(zeile) -> bool:
        """Erkennt Zeilen ohne Hardware, die nur in Global.VAR gehören."""
        hardware = str(zeile["Karte"]).strip()
        datentyp = str(zeile["Datentyp"]).strip()
        datenpunkt = str(zeile["Datenpunkte(14)"]).strip()
        return (
            hardware.lower() in ("", "0", "nan")
            and datentyp != "BkZl"
            and not datenpunkt.endswith("STOE100")
        )

    def build_ladder_diagram(self, zeile, element):
        """
        Verarbeitet eine einzelne Zeile; legt bei passenden Datentypen
        die Parameter fest und ruft ggf. den Netzwerkgenerator auf.
        """
        if self.is_global_only(zeile):
            return

        hardware = zeile["Karte"]
        self._set_current_args_back(element)
        self._update_row(zeile)
        if self.current_datentyp in self.BR_TYPEN and (
                hardware not in ['0', "nan", ''] and
                not pd.isna(hardware) or self.current_datentyp == "BkZl"
        ):
            self._set_datentyp(
                self.argumente.build_arguments(
                    self.zeile, self.current_datentyp, self.klartext,
                    self.group_dp_set
                    if self.current_datentyp == "BkSgSt" else self.dp_set
                )
            )
            self.current_args.update(self.argumente.current_args)
            self._call_KOP_function()
            self.logger.debug("LD gebildet")

    def build_sammelstoerung_networks(self, element):
        """Erzeugt je vorhandener Sammelstoermeldung genau ein BkAl-Netzwerk."""
        sammelstoerungen = self.df[
            (self.df["Datentyp"] == "BkAl")
            & self.df["Datenpunkte(14)"].astype(str).str.endswith("STOE100")
        ].drop_duplicates(subset=["Datenpunkte(14)"])

        for _, zeile in sammelstoerungen.iterrows():
            self.registry.execute(
                NetworkType.BKAL,
                klarterxtganz=zeile["Klartext(maximal 42 Zeichen)"],
                datenpunkt=zeile["Datenpunkte(14)"],
                networks=element,
                typ_flag="",
            )

    def create_ld_file(self, ld_pfad, network):
        """Schreibt das fertige Ladder‑XML‑Programm in eine Datei."""
        ld_content = (
            "PROGRAM _CYCLIC\n"
            "<?xml version=\"1.0\"?>\n"
            "<?ladder Version = 1.0?>\n"
            "<!-- Automation Studio Generated XML Section -->\n"
            f"{network}\n"
            "END_PROGRAM\n"
        )
        with open(ld_pfad, "w", encoding="utf-8") as f:
            f.write(ld_content)
        self.logger.debug("ld_Files erstellt")
