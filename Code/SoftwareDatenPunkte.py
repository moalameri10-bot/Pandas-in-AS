import pandas as pd
import logging
#abhängigkeit Klassen importieren 
from JsonRules import JsonRules
from ExcelDataFrame import ExcelDataFrame
from wb import build_ws

class SoftwaredatenpunktErzeuger(ExcelDataFrame):
    """
    Sammlung von Hilfsmethoden zur Verarbeitung der Excel-Datei mit
    Softwaredatenpunkten.  Erbt von ExcelDataFrame.
    """

    def __init__(self, excel_path, rulepath, read=True):
        self.logger = logging.getLogger(self.__class__.__name__)

        super().__init__(excel_path, rulepath, read)
        self.rules_engine = JsonRules(rulepath)
        self.anlagen_anzahl = 0
        self.gruppen = None
        self.source_excel_rows = self._build_source_excel_rows()
        self.dp_set = set(self.df['Datenpunkte(14)'].astype(str))

    def _build_source_excel_rows(self):
        """Ordnet Datenpunkte ihren ursprünglichen Zeilen in der Exceldatei zu."""
        source_rows = {}
        if self.df is None or "Datenpunkte(14)" not in self.df.columns:
            return source_rows

        for index, value in self.df["Datenpunkte(14)"].items():
            datapoint = str(value).strip()
            if datapoint.lower() in ("", "nan", "reserve", "muss"):
                continue
            source_rows.setdefault(datapoint, []).append(int(index) + 2)
        return source_rows
     
    def _set_anlagen_anzahl(self):
        """Zählt die echten Anlagen‑Gruppen (ohne Reserve/MUSS/... )."""
        anlagen_anzahl = self.gruppen.ngroups
        for name, gruppe in self.gruppen:
            if name in ["Reserve", "nan", "MUSS", ""] :
                anlagen_anzahl -= 1
        self.anlagen_anzahl = anlagen_anzahl 
        self.logger.debug("Anlagenanzahl erfolgreich erstellt") 

    def _set_group(self):
        """Gruppiert die Tabelle nach den ersten 7 Zeichen der DP-Spalte."""
        self.gruppen = self.build_group_by(
                self.df["Datenpunkte(14)"].str[:7]
            )
        self._set_anlagen_anzahl()
        self.logger.debug("Dataframe nach den ersten 7 Zeichen von Datenpunkt(14)")

    def _build_IO_Map(self):
        for idx, row in self.df.iterrows():
           
            # Zeilen mit leerem oder "nan" Datentyp überspringen
            if str(row["Datentyp"]).strip() in ("nan", "","MUSS"):
              continue

            self.df.at[idx,"Hardware Merker"] = (
                    row["Typ"]+ "_" +
                    row["Datenpunkte(14)"]
                    )
            match row["Typ"]:
                case "DI":
                    io_hilfe=["IX","DigitalInput"]
                case "DO":
                    io_hilfe=["QX","DigitalOutput"]
                case "AI":
                    io_hilfe=["IW","AnalogInput"]
                case "AT":
                    io_hilfe=["IW","Temperature"]
                case "AO":
                    io_hilfe=["QW","AnalogOutput"]
                case "":
                    continue
                case _:                                  # ← Fallback für unbekannte Typen
                    print(f"Unbekannter Typ: {row['Typ']} in Zeile {row}")
                    continue
            var_typ = "AI" if row["Typ"] == "AT" else row["Typ"]
            self.df.at[idx, "IO-Map"] = ( # type: ignore
                f'    {var_typ}_{row["Datenpunkte(14)"]} AT %'
                f'{io_hilfe[0]}."{row["Karte"]}-{row["Typ"]}{row["Modul-Nr."]}"'
                f'.{io_hilfe[1]}{row["IO-Nr"]};\n'
            )

    def _build_groups_based_on_data_points(self):
        """
        Erzeugt zusätzliche Zeilen gemäß Regeln aus JSON.
        Die JSON-Datei enthält für jeden Datentyp Bedingungen und
        Aktionen auf Zeilen.
        """
        alle_neuen_zeilen = []

        gruppen = self.build_group_by(self.df["Datentyp"].astype(str))
        
        self.logger.debug("Gruppierung anhand Datenpunkt fängt an")
        for datentyp, gruppe in gruppen:
            # Actions für den Datentyp holen (Liste von Dicts)
            actions = self.rules_engine.get_actions("build_group_based_datapoints", datentyp)
            if not actions:
                    continue
            
            for idx, row in gruppe.iterrows():                   
                
                # Prüfen, ob die Zeile die Bedingungen erfüllt
                if not self.rules_engine.conditions_fulfilled("build_group_based_datapoints", datentyp, row, self.dp_set):
                    continue
                
                original_dp = str(row["Datenpunkte(14)"])
                basis_spalten =  list(self.df.columns[3:8])
                dp_liste_original = list(original_dp)
                # Jede Action separat anwenden
                for action in actions:
                    # Spalten auswählen (Basis + Action-spezifisch)
                    spalten = basis_spalten+ action.get("columns", [])
                    neue_zeile = row[spalten].copy()
                    dp_liste = dp_liste_original.copy()

                    # Datenpunkte(14) dynamisch anwenden
                    for idx_str, value in action.get("Datenpunkte(14)", {}).items():
                        dp_liste[int(idx_str)] = value
    
                    neue_zeile["Datenpunkte(14)"] = "".join(dp_liste)    
                    for key, value in action.items():

                        if key in ("Datenpunkte(14)", "columns"):
                            continue

                        # Klartext → anhängen
                        if key == "Klartext(maximal 42 Zeichen)":
                            neue_zeile[key] = (
                                str(neue_zeile.get(key, "")) + str(value)
                            )

                        # alles andere → direkt setzen
                        else:
                            neue_zeile[key] = value

                    alle_neuen_zeilen.append(neue_zeile)
        # Alle neuen Zeilen am Ende anhängen
        if alle_neuen_zeilen:
            self.append_rows(alle_neuen_zeilen)  
            self.logger.debug("Gruppierung anhand Datenpunkt erfolgreich beendet")
        
    def _build_sammelstoerungen(self):
        """
        Fügt für jede Anlage eine Sammelstörung (Typ BkAl) hinzu.
        Der Name wird aus der Gruppe abgeleitet.
        """
        gruppen = self.build_group_by(
                self.df["Datenpunkte(14)"].str[:7]
            )

        self.logger.debug("Sammelstörung Bilden fängt an")
        neue_zeilen = []

        for name, gruppe in gruppen:

            name_str = str(name).strip()

            if name_str.lower() in ["reserve", "nan", "muss", "ust", ""]:
                continue

            zeile = {col: "" for col in self.df.columns}

            start = "Werk"
            end = "Datentyp"

            cols = self.df.columns[
                self.df.columns.get_loc(start):
                self.df.columns.get_loc(end)+1
            ]

            zeile.update(gruppe.iloc[0][cols].to_dict())

            safe = name_str.replace(" ", "_")

            zeile["Datenpunkte(14)"] = safe + "STOE100"
            zeile["Klartext(maximal 42 Zeichen)"] = f"Sammelstoermeldung {safe}"
            zeile["Datentyp"] = "BkAl"

            neue_zeilen.append(zeile)

        if neue_zeilen:
            self.append_rows(neue_zeilen)
            self.logger.debug("Smmelstörung wurde beendet")

    def _build_allgemeine_daten(self, df_allgemein_path):
        """
        Allgemeine Punkte aus einer zweiten Excel-Datei einlesen und
        an das Ende des DataFrames anhängen; beim DP/Klartext
        SPS-Nummer einfügen.
        """
        self.logger.debug("Erstellung der allgemeinen Punkte fängt an")
        df_allgemein = self.read_excel(df_allgemein_path)
        # ---------------- Source-Daten vorbereiten ----------------
        # Erste 2 Zeilen ignorieren
        df_source_data = self.df.iloc[2:].reset_index(drop=True)

        # Erste echte Datenzeile nehmen (Werk / SPS / Geb sind gruppenweit gleich)
        werk = df_source_data["Werk"].iloc[0]
        sps_raw = df_source_data["SPS-Nr."].iloc[0]
        geb = df_source_data["Geb.Nr."].iloc[0]

        # SPS korrekt formatieren (z.B. 401 -> 0401)
        try:
            sps_nummer = str(int(sps_raw)).zfill(4)
        except:
            self.logger.exception(f"SPS-Nr. ist nicht numerisch: {sps_raw}")
            raise

        # ---------------- Allgemeine Liste vorbereiten ----------------
        # Erste Zeile ignorieren
        df_allg_data = df_allgemein.iloc[0:].reset_index(drop=True)

        # Werk / SPS / Geb befüllen
        df_allg_data["Werk"] = werk
        df_allg_data["SPS-Nr."] = sps_raw
        df_allg_data["Geb.Nr."] = geb

        # ---------------- Datenpunkte(14) anpassen ----------------
        if "Datenpunkte(14)" in df_allg_data.columns:
            dp = df_allg_data["Datenpunkte(14)"].astype(str)

            df_allg_data["Datenpunkte(14)"] = (
                dp.str[:3] + sps_nummer + dp.str[7:]
            )

        # ---------------- Klartext nur bei NSx anpassen ----------------
        if "Klartext(maximal 42 Zeichen)" in df_allg_data.columns:

            mask_nsx = df_allg_data["Klartext(maximal 42 Zeichen)"] \
                .str.contains("NSx", na=False)

            kt = df_allg_data.loc[mask_nsx, "Klartext(maximal 42 Zeichen)"]

            df_allg_data.loc[mask_nsx, "Klartext(maximal 42 Zeichen)"] = (
                kt.str[:3] + sps_nummer + kt.str[7:]
            )

        # ---------------- Anhängen ----------------
        self.df = pd.concat([self.df, df_allg_data], ignore_index=True)
        self.logger.debug("allgemeine Punkte wurden erfolgreich erstellt")
    
    def _finalize_dataframe(self) :
        """Nachbearbeitung vor Ausgabe: Längen berechnen, sortieren etc."""
        # Befüllen von Spalten Länge Variable und Länge Klartext
        self.calculate_column_length(
            "Datenpunkte(14)",
            "Länge Variable",
            start_row=2
        )

        self.calculate_column_length(
            "Klartext(maximal 42 Zeichen)",
            "Länge Klartext (max 42)",
            max_length=42,
            start_row=2
        )

        self.df= self.sort_ascending(
            by = ["Rack", "Modul-Nr.", "IO-Nr", "Anschluß"],
            df= self.df,
            keep_first_rows=1
        )
        self.logger.info("Dataframe wurde finaliziert")
    
    def build_dataframe_with_sw_data_points(self, df_ref_path, df_allgemein_path) -> pd.DataFrame:
        """
        Öffentliche Methode, die nacheinander alle internen Schritte
        ausführt und das bearbeitete DataFrame zurückgibt.
        """
        self.build_referenz_dataframe(df_ref_path)
        self.df["Datenpunkte(14)"] = self.df["Datenpunkte(14)"].astype(str) 
        self._build_IO_Map()          
        
        self._build_allgemeine_daten(df_allgemein_path)
        self._build_sammelstoerungen()
        self._build_groups_based_on_data_points()
        self.df= self._prepare_dataframe(self.df)
        self._finalize_dataframe()
        self.dp_set = set(self.df["Datenpunkte(14)"].astype(str))
        self._set_group()
        self.logger.info("DF mit SW erstellt")
        return self.df
    
    def extract_excel_with_softwrare_dp(self, output_path):
        """Schreibt die bearbeitete Tabelle in eine neue Excel-Datei."""
        self.remove_unnamed()
        self.write_excel(output_path)
        build_ws(output_path)
