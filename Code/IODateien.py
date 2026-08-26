from pathlib import Path
import pandas as pd
class IODateien:

    def __init__(self, monitor_path, mapping_path):
        self.code = Path(monitor_path).read_text(encoding="utf-8")
        self.var_code = Path(mapping_path).read_text(encoding="utf-8")

    def add_monitor_code(self, df):
        self.code = self.code.replace(
        "// <AUTO_INSERT>",
        "// <AUTO_INSERT>\n"
        +'    strcpy(IOMonitor[0].Name, "Baugr. X20CMR100-KF1");\n'
        +'    strcpy(IOMonitor[1].Name, "Baugr. X20CS1030-KF2");\n'
        + self._generate_code(df)[0])

    def add_mapping_code(self, df):

        self.var_code = self.var_code.replace(
            "    *<AUTO_INSERT>",
            self._generate_code(df)[1]+
            '	::IOMON:IOMonitor[0].PortState AT %IX."X20CMR100-KF1".ModuleOk;\n'+
            '	::IOMON:IOMonitor[1].PortState AT %IX."X20CS1030-KF2".ModuleOk;\n'+
            self._generate_code(df)[2]
        )

    def _generate_code(self, df):

        MAX_LEN = 42

        # NaN -> "" und Strip
        df = df.fillna("").astype(str).apply(lambda x: x.str.strip())

        # Filter: nur gültige Karten und IO-Maps
        mask = (~df["Karte"].isin(["0", "nan", ""])) & (~df["IO-Map"].isin(["0", "nan", ""]) & (~df["Datenpunkte(14)"].isin(["Reserve","nan","","MUSS"])))
        df_valid = df[mask].copy()

        # Erste Zeile überspringen
        df_valid = df_valid.iloc[0:]
        
        mask2 = (~df["Karte"].isin(["0", "nan", "","MUSS","muss"]))
        df_valid_2 =df[mask2].copy()
        
        
        df_valid_2["Modul-Nr."] = (
            pd.to_numeric(df_valid_2["Modul-Nr."], errors="coerce")
            .astype("Int64")
            .astype("string")
        )

        df_valid_2["text_mapping"] = (
            df_valid_2["Karte"].astype("string")
            + "-"
            + df_valid_2["Typ"].astype("string")
            + df_valid_2["Modul-Nr."]
        )
        # Lines Mapping1
        lines_mapping1 = [
            f'    {x}\n'
            for x in df_valid["IO-Map"]
        ]

        # Lines Mapping2: nur wenn Modul sich ändert
        df_valid_2["prev_mod"] = df_valid_2["Modul-Nr."].shift(1)
        df_valid_2["new_module"] = df_valid_2["Modul-Nr."] != df_valid_2["prev_mod"]

        zaehler = 2
        lines_mapping2 = []
        lines_monitor=[]
        for _, row in df_valid_2.iterrows():
            if row["new_module"]:
                lines_monitor.append(
                    f'    strcpy(IOMonitor[{zaehler}].Name, "Baugr. {row.text_mapping}");\n'
                )
                lines_mapping2.append(
                    f'    ::IOMON:IOMonitor[{zaehler}].PortState AT %IX."{row.text_mapping}".ModuleOk;\n'
                )
                zaehler += 1

        return (
            "".join(lines_monitor),
            "".join(lines_mapping1),
            "".join(lines_mapping2),
        )
    
    def build_mapping(self,df,mapping_pfad):
        self.add_mapping_code(df)
        Path(mapping_pfad).write_text(self.var_code, encoding="utf-8")
        
    def build_monitoring(self,df,monitoring_pfad):
        self.add_monitor_code(df)
        Path(monitoring_pfad).write_text(self.code, encoding="utf-8")
    