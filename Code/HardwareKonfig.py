from copy import deepcopy
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import string 
import itertools
import pandas as pd


HARDWARE_NAMESPACE = "http://br-automation.co.at/AS/Hardware"
NS = {"hw": HARDWARE_NAMESPACE}


class HardwareGenerator:
    """Erzeugt die Automation-Studio-Hardwarekonfiguration aus der DP-Liste."""
    

    INVALID_VALUES = {"", "0", "nan", "muss", "reserve"}
    IO_COLUMNS = ("Rack", "Modul-Nr.", "Karte", "Typ")
    VERSION = {
        "AI":"1.2.0.0",
        "AO":"1.3.0.0",
        "AT":"1.4.0.0",
        "DI":"1.4.0.0",
        "DO":"1.5.0.0",
        "TB12":"1.0.0.0",
        "BM11":"1.0.0.0",
        "BT9100" : "1.3.0.0",
        "BR9300" : "1.3.0.0",
        "BM01" : "2.2.0.0"
        }
    modul_anzahl = 2
    reciever_anzahl = 0

    def __init__(self,template_path):
        self.template_path = Path(template_path)
        self.template_root = ET.parse(self.template_path).getroot()
        self.templates = self._index_module_templates()
    @classmethod
    def buchstabe(self, target):
        ergebnis =""

        while True:
            target ,rest = divmod(target, 26)
            ergebnis = chr(ord("a")+rest)+ergebnis

            if target == 0:
                return ergebnis

            target -= 1


    @classmethod
    def _add_module(self,root):
        karte=None
        typ=None
        Modul_Nr= None
        letter= self.buchstabe(self.modul_anzahl)
        letter_old  = self.buchstabe(self.modul_anzahl - 1)

        module1 = ET.Element(root, "Module")
        module1.set("Name", f'{karte}-{typ}{Modul_Nr}')
        module1.set("Type",karte)
        module1.set("Version",self.VERSION.get(typ))

        connect1 = ET.SubElement(module1,"Connection")
        connect1.set("Connector", "SS1")
        connect1.set("TargetModule", f'X20TB12{letter}')
        connect1.set("TargetConnector", "SS")

        connect2 = ET.SubElement(module1,"Connection") 
        connect2.set("Connector", "SL")
        connect2.set("TargetModule", f'X20BM11{letter}')
        connect2.set("TargetConnector", "SL1")

        module2 = ET.Element(root, "Module")
        module2.set("Name", f'X20TB12{letter}')
        module2.set("Type","X20TB12")
        module2.set("Version",self.VERSION.get("TB12"))
        
        
        module3 = ET.Element(root, "Module")
        module3.set("Name", f'X20BM11{letter}')
        module3.set("Type","X20BM11")
        module3.set("Version",self.VERSION.get("BM11"))

        connect3 = ET.SubElement(module3,"Connection") 
        connect3.set("Connector", "X2X1")
        connect3.set("TargetModule", f'X20BM11{letter_old}')
        connect3.set("TargetConnector", "X2X2")

    @classmethod
    def _add_transmitter_module(self,root):
        karte=None
        typ=None
        Modul_Nr=None
        rack=None
        
        transmitter_nr = rack*100 - 1
        
        letter= self.buchstabe(self.modul_anzahl)
        letter_old  = self.buchstabe(self.modul_anzahl - 1)
        
        #Transmitter
        module1 = ET.Element(root, "Module")
        module1.set("Name", f'X20BT9100-KF{transmitter_nr}')
        module1.set("Type","X20BT9100")
        module1.set("Version",self.VERSION.get("BT9100"))

        connect1 = ET.SubElement(module1,"Connection")
        connect1.set("Connector", "SS1")
        connect1.set("TargetModule", f'X20TB12{letter}')
        connect1.set("TargetConnector", "SS")

        connect2 = ET.SubElement(module1,"Connection") 
        connect2.set("Connector", "SL")
        connect2.set("TargetModule", f'X20BM11{letter}')
        connect2.set("TargetConnector", "SL1")

        module2 = ET.Element(root, "Module")
        module2.set("Name", f'X20TB12{letter}')
        module2.set("Type","X20TB12")
        module2.set("Version",self.VERSION.get("TB12"))
        
        
        module3 = ET.Element(root, "Module")
        module3.set("Name", f'X20BM11{letter}')
        module3.set("Type","X20BM11")
        module3.set("Version",self.VERSION.get("BM11"))

        connect3 = ET.SubElement(module3,"Connection") 
        connect3.set("Connector", "X2X1")
        connect3.set("TargetModule", f'X20BM11{letter_old}')
        connect3.set("TargetConnector", "X2X2")

    @classmethod
    def _add_reciever_module(self,root):
        rack=None
        reciever_nr = rack*100
        letter= self.buchstabe(self.modul_anzahl)
        letter_reciever = self.buchstabe(self.reciever_anzahl)
        letter_transmitter = self.buchstabe(self.modul_anzahl-1)
        #reciever 
        module1 = ET.Element(root, "Module")
        module1.set("Name", f'X20BR9300-KF{reciever_nr}')
        module1.set("Type","X20BR9300")
        module1.set("Version",self.VERSION.get("BR9300"))

        connect1 = ET.SubElement(module1,"Connection")
        connect1.set("Connector", "SS1")
        connect1.set("TargetModule", f'X20TB12{letter}')
        connect1.set("TargetConnector", "SS")

        connect2 = ET.SubElement(module1,"Connection") 
        connect2.set("Connector", "SL")
        connect2.set("TargetModule", f'X20BM01{letter_reciever}')
        connect2.set("TargetConnector", "SL1")

        connect3 = ET.SubElement(module1,"Connection") 
        connect3.set("Connector", "X2X1")
        connect3.set("TargetModule", f'X20BT9100{letter_transmitter}')
        connect3.set("TargetConnector", "X2X1")

        cable1 = ET.SubElement(connect3, "Cable")
        cable1.set("Type","X2XCable")
        cable1.set("Length", "10")
        cable1.set("Version", "1.0.0.3")

        module2 = ET.Element(root, "Module")
        module2.set("Name", f'X20TB12{letter}')
        module2.set("Type","X20TB12")
        module2.set("Version",self.VERSION.get("TB12"))
        
        
        module3 = ET.Element(root, "Module")
        module3.set("Name", f'X20BM01{letter_reciever}')
        module3.set("Type","X20BM01")
        module3.set("Version",self.VERSION.get("BM01"))




    def build_HW(self, df):
        ET.register_namespace("", HARDWARE_NAMESPACE)
        root = deepcopy(self.template_root)
        rack_old = None
        rack = (df["Rack"].astype(str).str.strip())
        rack_old = rack
        

        for Typ in self.typ(df):  
            if (rack != rack_old):
                self ._add_transmitter_module(root)
                self.modul_anzahl += 1
                self._add_reciever_module(root)
                self.modul_anzahl += 1

            self._add_module(root, Typ)
            self.modul_anzahl += 1
                
        return ET.ElementTree(root)

if __name__ == "__main__":

    print (HardwareGenerator.buchstabe(2))