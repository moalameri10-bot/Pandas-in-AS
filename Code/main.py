import os
import shutil
import traceback
import datetime
from PathManager import PathManager
from BundRLD import BundRLD
from Networks import Networks
from SastcGenerator import SastcGenerator
from Package import Package
from IODateien import IODateien
from BurklimatNG import BurklimatNG
from HardwareGenerator import HardwareGenerator
from DataValidator import DataValidationError, DataValidator
from SwConfigurationGenerator import SwConfigurationGenerator

#für Debuggen 
#from logging_setup import setup_logging


def process_group_row(df, sast, zeile, network_element):
    """Verarbeitet eine Zeile getrennt für SAST-ST und Hardware-Ladder."""
    sast.set_l1_l4_l5(zeile)

    if not df.is_global_only(zeile):
        df.build_ladder_diagram(zeile, network_element)


def write_error_log(error, directory=".", timestamp=None):
    """Schreibt fachliche Fehler kompakt, technische Fehler mit Traceback."""
    timestamp = timestamp or datetime.datetime.now().strftime("%Y.%m.%d_%H-%M")
    log_filename = os.path.join(directory, f"error_{timestamp}.log")

    with open(log_filename, "w", encoding="utf-8") as file:
        file.write(f"Fehlerprotokoll vom {timestamp}\n\n")
        if isinstance(error, DataValidationError):
            file.write("Validierungsfehler in Var_Eplan.xlsx\n\n")
            file.write("\n".join(f"- {item}" for item in error.errors))
            file.write("\n")
        else:
            traceback.print_exception(error, file=file)

    return log_filename


def main():

    # Pfade Objekte erstellen und setzen
    pfade=PathManager()
    pfade.build_projekt()
    pf_dict=pfade.build()
    

    # package Objekt für package.pkg erstellen
    package = Package()
    # package Baum erstellen 
    package.set_package()
    # network Objekt für cyclic.ld erstellen
    network = Networks()
    sammelstoerung_network = Networks()
    sammelstoerung_network.set_networks()


    # Data Frame Objekt erstellen
    df = BundRLD(pf_dict.get("excel_path_var"),pf_dict.get("rulepath"),pf_dict.get("excel_path_ref"),pf_dict.get("excel_path_allgemein"),network.element)

    # Fachliche Eingabedaten vor jeder Dateiausgabe gemeinsam prüfen
    DataValidator().validate(df.df, df.source_excel_rows)

    # Excel Datei mit Software Datenpunkte erstellen
    df.extract_excel_with_softwrare_dp(pf_dict.get("excel_path_output"))    

    #IOMapping- und IOMonitoring-Datei erstellen
    iodateien=IODateien(pf_dict.get("IOMonitoring_input"), pf_dict.get("IOMapping_input"))
    iodateien.build_monitoring(df.df,pf_dict.get("IOMonitoring_output"))
    iodateien.build_mapping(df.df,pf_dict.get("IOMapping_output"))
    
    #globale Variable-Datei erstellen 
    gl_var = BurklimatNG(pf_dict.get("rulepath"),pf_dict.get("data_dir"))
    gl_var.build_ng_datei(df.df,pf_dict.get("BurklimatNG_output"))

    # Hardwarekonfiguration aus den IO-Karten der Datenpunktliste erstellen
    hardware = HardwareGenerator(pf_dict.get("hardware_template_path"))
    hardware.write(df.df, pf_dict.get("hardware_output_path"))

    # CPU-Softwarekonfiguration mit einem Task je erkannter Anlage erstellen
    sw_configuration = SwConfigurationGenerator(
        pf_dict.get("sw_configuration_template_path")
    )
    sw_configuration.write(
        df.df,
        pf_dict.get("sw_configuration_output_path"),
    )

    # Sast Objekt erstellen für SAST.var und SASTCyclic.st
    sast=SastcGenerator(pf_dict.get("data_dir"),df.anlagen_anzahl)


    # über die Gruppen von df iterieren 
    for name, gruppe in df.gruppen: # type: ignore
        
        # ungültige Gruppenname ignorieren 
        if name in ["Reserve", "nan", "MUSS", ""]:
            continue    
        
        # df gruppennamen setzen
        gruppen_name_safe=df.build_groups(name)      
        gruppe = df.gruppe
        # Package- und Network-Baum erweitern 
        package.set_objekt_element(gruppen_name_safe)
        network.set_networks()

        # Sast linen bauen  
        sast.set_l_l1_l2_vl(gruppen_name_safe)
        
        # über die Zeilen vom Dataframe iterieren 
        for idx, zeile in gruppe.iterrows():
            # SASTCyclic.st berücksichtigt Hardware- und Software-Datenpunkte.
            # Der Global-only-Filter gilt nur für die Ladder-Erzeugung.
            process_group_row(df, sast, zeile, network.element)
            
        # Pfade und Ordnern für Hardware  
        pfade.build_and_create("anlagen_ordner",gruppen_name_safe=gruppen_name_safe)
        pfade_intern=pfade.build(loop=False,gruppen_name_safe=gruppen_name_safe)
        
        # ld_Dateien erstellen
        df.create_ld_file(pfade_intern.get("ld_path"),network.get_networks())

        # Package.pkg-Datei zusammensetzen     
        package.build_package(pf_dict.get("pkg_path"))
                       
        # standart IEC_path und Var_path in jedem Anlagenordner reinkopieren
        shutil.copy(pfade_intern.get("IEC_path"), pfade_intern.get("anlagen_ordner")) # type: ignore # überschreibt ggf. vorhandene Dateien    
        shutil.copy(pfade_intern.get("Var_path"), pfade_intern.get("anlagen_ordner"))  # type: ignore # überschreibt ggf. vorhandene Dateien

    # sast_var und sast_st erstellen 
    sast.build_sast_dateien(
        pf_dict.get("sast_var_path"),
        pf_dict.get("sast_st_path"),
    )

    # Alle Sammelstoerungsnetzwerke gemeinsam in eine Cyclic.ld schreiben
    df.build_sammelstoerung_networks(sammelstoerung_network.element)
    pfade.build_and_create("sast_ld_dir")
    df.create_ld_file(
        pf_dict.get("sast_ld_path"), sammelstoerung_network.get_networks()
    )


if __name__ == "__main__":
    
    try:
        #für Debuggen 
        #setup_logging()
        print ("Die Dateien werden erstellt.\nBitte Warte.....")
        main()
        print ("Die Dateien wurden erfolgreich erstellt.")
        input("Drück Enter zum Beenden")

    except Exception as error:
        log_filename = write_error_log(error)

        print(f"Ein Fehler ist aufgetreten! Details findest du in {log_filename}.")
        input("Drück Enter zum Beenden")
