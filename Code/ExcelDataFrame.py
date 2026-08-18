import pandas as pd
import logging

from logging_setup import setup_logging

class ExcelDataFrame:
    """
    Basisklasse, die ein aus Excel eingelesenes pandas‑DataFrame einkapselt
    und eine Reihe von Hilfsmethoden zum Säubern, Sortieren und Kopieren
    von Daten anbietet. Der Konstruktor liest die Datei automatisch ein,
    sofern der Aufrufer dies nicht verhindert.
    """

    
    def __init__(self, excel_path: str, rulepath="", read: bool = True):
        # Logger für diese Klasse einrichten
        self.logger = logging.getLogger(self.__class__.__name__)
        
        # Pfad zur Original‑Exceldatei
        self.path = excel_path
        self.df: pd.DataFrame | None = None
        # optionales Regelverzeichnis
        self.rulepath = rulepath
        if read:
            # beim Erzeugen einlesen
            self.df = self.read_excel(excel_path)
    
    def read_excel(self, path, **read_kwargs) -> pd.DataFrame:
        """
        Exceldatei in ein DataFrame lesen, erste Bereinigung durchführen
        und deutsche Umlaute ersetzen.

        Es können beliebige Keyword‑Argumente an pandas.read_excel
        weitergegeben werden.
        """
        try:
            df = pd.read_excel(
                path,
                dtype=object,
                engine="openpyxl",
                **read_kwargs
            )
            df = self._prepare_dataframe(df)
            df = self._replace_umlauts_in_dataframe(df)
            self.logger.debug(f"die Datei {path} wurde erfolgreich gelesen")
            return df
        
        except Exception:
            self.logger.exception(f"Fehler beim lesen der Excel-Datei: {path}")
            raise

    def write_excel(self, target_path: str ):
        """
        Interne Tabelle in eine Excel‑Datei schreiben.
        Benutzt den xlsxwriter‑Engine.
        """
        try:
            self.df.to_excel(target_path, index=False, engine="xlsxwriter")
            self.logger.debug(f"datei wurde in {target_path} geschrieben")
        except Exception:
            self.logger.exception(f"Fehler beim Schreiben der Excel-Datei")
            raise

    def _prepare_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Frisch eingelesenes DataFrame nachbearbeiten:
        * Spaltennamen trimmen und normalisieren
        * vollständig leere Zeilen entfernen
        * NaN → leere Strings, alle Werte in `str` umwandeln
        * Whitespace in allen Zellen entfernen
        """
        df = df.copy()
        # Spaltennamen bereinigen: Leerzeichen entfernen und Zeilenumbrüche löschen
        df.columns = df.columns.astype(str).str.strip().str.replace("\n", "", regex=False)
        
        # Leere Zeilen nur löschen, falls das DataFrame nicht komplett leer ist
        if not df.empty:
            df = df.dropna(how="all")
        # NaN zu leeren Strings & alles zu String
        df = df.fillna("").astype(str)
        # Whitespace in allen Zellen entfernen
        df = df.astype(str).apply(lambda col: col.map(str.strip))
        # Leere Spaltennamen wirklich leer lassen (nicht als "nan" speichern)
        df.columns = [col.strip() if col.strip() != "" else "" for col in df.columns]
        self.logger.debug("Dataframe ist vorbereitet")
        return df

    def _replace_umlauts_in_dataframe(self, df: pd.DataFrame,
                                      columns: list[str] | None = None) -> pd.DataFrame:
        """
        Ersetzt deutsche Umlaute in allen Zellen der angegebenen Spalten
        (oder aller Spalten, falls `columns` None ist).
        Nutzt die statische Methode `replace_umlauts()`.
        """
        df = df.copy()

        if columns is None:
            columns = df.columns

        for col in columns:
            if col in df.columns:
                df[col] = df[col].apply(self.replace_umlauts)
        self.logger.debug("Umlaute wurden ersetzt")

        return df

    def build_referenz_dataframe(self, ref_excel_path: str) -> pd.DataFrame:
        """
        Referenz‑Excel laden und ein neues DataFrame erzeugen, das dieselben
        Spalten besitzt wie die Referenz. Werte werden aus dem aktuellen
        DataFrame kopiert, fehlende Spalten werden mit leeren Strings
        aufgefüllt.
        """
        # Referenz-DataFrame laden (nur Spalten relevant)
        df_ref = self.read_excel(ref_excel_path)
        
        # Neues DataFrame: gleiche Spalten wie Referenz, Zeilenanzahl wie self.df
        df_new = pd.DataFrame(columns=df_ref.columns)
        
        # Werte kopieren, falls Spalte existiert
        for col in df_ref.columns:
            if col in self.df.columns:
                df_new[col] = self.df[col]
            else:
                df_new[col] = ""  # fehlende Spalte → leer auffüllen

        # self.df aktualisieren
        self.df = df_new
        self.logger.debug("referenz wurde gebildet")

        return df_new
 
    def sort_ascending(self, by: list[str] | str, df, keep_first_rows: int = 0):
        """
        DataFrame nach einer oder mehreren Spalten aufsteigend sortieren.
        Für die Sortierung werden numerische Hilfswerte verwendet, ohne die
        ursprünglichen Zellinhalte zu verändern.
        Optional können die ersten N Zeilen in ihrer Reihenfolge behalten
        werden.
        """
        try:
            # Falls nur ein Spaltennamen als String übergeben, zu Liste konvertieren
            if isinstance(by, str):
                by = [by]

            missing = [col for col in by if col not in df.columns]
            if missing:
                raise KeyError(
                    f"Sortierspalten fehlen: {', '.join(missing)}"
                )

            def numeric_sort_key(series):
                return self.konvert_to_number(series)

            if keep_first_rows > 0:
                # Erste N Zeilen separieren, Rest sortieren, dann zusammenführen
                head = df.iloc[:keep_first_rows]
                tail = df.iloc[keep_first_rows:].sort_values(
                    by=by,
                    key=numeric_sort_key,
                    kind="stable",
                )
                df = pd.concat([head, tail], ignore_index=True)
            else:
                # Alles sortieren
                df = df.sort_values(
                    by=by,
                    key=numeric_sort_key,
                    kind="stable",
                ).reset_index(drop=True)
            self.logger.debug(f"die Spalte {by} wurde sortiert")
            return df
        except Exception:
            self.logger.exception("Fehler beim sortieren")
            raise

    def build_group_by(self, by) -> pd.core.groupby.generic.DataFrameGroupBy:
        """
        Wrapper um pandas.DataFrame.groupby mit Logging.
        Gruppiert das interne DataFrame nach einer Spalte/Serie.
        """
        try:
            grouped = self.df.groupby(by)
            self.logger.debug(f"Data Frame wurde gruppiert")
            return grouped
        except Exception:
            self.logger.error(f"Data Frame konnte nach {by} nicht gruppiert werden")
            raise

    def remove_unnamed(self):
        """
        Ersetzt alle leeren oder mit 'Unnamed' beginnenden Spaltennamen
        durch wirklich leere Strings (saubere Säuberung).
        """
        self.df.columns = [col if str(col).strip() != "" and
                           not str(col).startswith("Unnamed") else ""
                           for col in self.df.columns]

    def append_rows(self, rows: pd.DataFrame | list[dict]):
        """
        Neue Zeilen an das interne DataFrame anhängen.
        Akzeptiert entweder ein anderes DataFrame oder eine Liste von Dicts.
        """
        try:
            # Falls Liste von Dicts, zu DataFrame konvertieren
            if isinstance(rows, list):
                rows = pd.DataFrame(rows)
            rows = rows.fillna("").astype(str)
            # An das bestehende DataFrame anhängen
            self.df = pd.concat([self.df, rows], ignore_index=True)
            self.logger.debug(f"{len(rows)} Zeilen angehängt")
        except Exception:
            self.logger.exception("Fehler beim Anhängen der Zeilen")
            raise

    def calculate_column_length(self, source_column: str, target_column: str,
                                max_length: int = None, start_row: int = 0):
        """
        Berechnet die Stringlänge der Werte in `source_column` und 
        speichert das Ergebnis in `target_column`.
        Optional: Länge begrenzen auf `max_length` und ab Zeile `start_row`
        beginnen.
        """
        if source_column not in self.df.columns:
            raise KeyError(source_column)

        # Länge jedes Eintrags berechnen
        lengths = self.df[source_column].astype(str).str.len()

        # Optional: auf Maximum begrenzen
        if max_length is not None:
            lengths = lengths.clip(upper=max_length)

        # In Zielspalte ab start_row eintragen
        self.df.loc[start_row:, target_column] = lengths[start_row:].astype(str)
        self.logger.debug("länge der column wurden berechnet")
    
    def recognize_first_occurrence(self, column: str,
                                   return_indices: bool = False) -> pd.Index | pd.DataFrame:
        """
        Erkennt Zeilen, bei denen sich der Wert in `column` gegenüber der
        vorherigen Zeile ändert (also das erste Vorkommen jedes eindeutigen
        Wertes).

        Gibt entweder die Zeilen oder die Indizes zurück, je nach `return_indices`.
        """
        if column not in self.df.columns:
            raise KeyError(column)

        # Maske: wo ist der Wert anders als in der Zeile davor?
        mask = self.df[column] != self.df[column].shift(1)
        indices = self.df.index[mask]

        if return_indices:
            self.logger.debug("von 'recognize_first_occurrence' Index wurde zurückgegeben")
            return indices
        
        self.logger.debug("von 'recognize_first_occurrence' Dataframe wurde zurückgegeben")
        return self.df.loc[indices].copy()
    
    @staticmethod
    def replace_umlauts(text: str) -> str:
        """
        Ersetzt deutsche Umlaute in einem String durch ASCII-Äquivalente.
        ä→ae, ö→oe, ü→ue, ß→ss, etc.
        """
        if not isinstance(text, str):
            return text

        ersetzungen = {
            "ä": "ae", "ö": "oe", "ü": "ue",
            "Ä": "Ae", "Ö": "Oe", "Ü": "Ue",
            "ß": "ss"
        }

        for alt, neu in ersetzungen.items():
            text = text.replace(alt, neu)
        
        return text

    @staticmethod
    def konvert_to_number(series: pd.Series) -> pd.Series:
        """
        Versucht, eine Series zu numerischen Werten zu konvertieren.
        Fehlerhafte Einträge werden zu NaN.
        """
        return pd.to_numeric(series, errors="coerce")

    @staticmethod
    def copy_columns_between(target_df: pd.DataFrame, source_df: pd.DataFrame,
                              columns: list[str], start_row: int = 0,
                              only_if_empty: bool = True):
        """
        Kopiert angegebene Spalten von `source_df` nach `target_df`.
        Wenn `only_if_empty` True ist, werden nur leere Zellen in der
        Zieldatei überschrieben.
        Zeilen über das Ende der Quelle hinaus werden mit dem letzten
        Wert gefüllt.
        """
        target_len = len(target_df)
        source_len = len(source_df)

        for col in columns:
            if col not in target_df.columns or col not in source_df.columns:
                continue

            # Source-Slice mit Start-Offset laden
            source_slice = source_df.loc[start_row:].reset_index(drop=True)
            source_col = source_slice[col]

            # Falls Ziel länger als Quelle → letzte Zeile wiederholen
            if len(source_col) < target_len:
                last_value = source_col.iloc[-1]
                repeat_values = pd.Series([last_value] * (target_len - len(source_col)))
                source_col = pd.concat([source_col, repeat_values], ignore_index=True)
            else:
                source_col = source_col.iloc[:target_len]

            # Ziel-Spalte auswählen
            target_col = target_df[col]

            # Kopieren
            if only_if_empty:
                # Nur leere Zellen überschreiben
                mask = (target_col == "") | target_col.isna()
                target_df.loc[:, col] = target_col.mask(mask, source_col.fillna("").astype(str))
            else:
                # Alles überschreiben
                target_df.loc[:, col] = source_col.fillna("").astype(str)
    
    @staticmethod
    def check_if_empty(zelle) -> bool:
        """
        Prüft, ob eine Zelle leer oder NaN ist.
        Gibt True zurück, falls leer; False sonst.
        """
        return pd.isna(zelle)
    
if  __name__=="__main__":
    from PathManager import PathManager
    
    # Testkode: Pfade laden, Logger starten, Datei verarbeiten
    pfade = PathManager()
    pf_dict = pfade.build()
    setup_logging()
    exceldata = ExcelDataFrame(pf_dict.get("excel_path_var"))
    exceldata.build_group_by("Datentyp")
    exceldata.write_excel("zu")
