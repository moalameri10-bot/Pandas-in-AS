# Pandas-in-AS

Dieses Programm verarbeitet Datenpunkte und erzeugt daraus die benötigten Importdateien für Automation Studio.

## Vorbereitung und Ausführung

1. Die zu verarbeitenden Daten müssen in die Datei `Var_Eplan.xlsx` im Ordner `Datenpunktliste_von_Programmierung` kopiert werden. Dabei sind besonders die rot markierten Zellen zu beachten: Sie weisen entweder auf eine falsche Zuordnung oder auf fehlende Informationen hin. Diese Fehler müssen vor der Ausführung geprüft und korrigiert werden.

2. Nach dem Einfügen und Prüfen der Daten muss die Excel-Datei gespeichert und vollständig geschlossen werden. Erst danach darf das Programm ausgeführt werden.

3. Nach einer fehlerfreien Generierung befinden sich alle für den Import in Automation Studio benötigten Dateien im Ordner `SPS_Import_Dateien`.

## Import in Automation Studio

### Hardwarekonfiguration

Als Erstes muss die generierte Datei `Hardware.hw` aus dem Ordner `SPS_Import_Dateien/HW_konfiguration` in den Automation-Studio-Projektordner `Physical/BkNG` kopiert werden. Eine dort bereits vorhandene Datei muss dabei ersetzt werden.

Die Datei `Hardware.hw` enthält die verwendete Hardwarekonfiguration. Folgende Module werden angelegt:

1. Die Steuerung `PLC1` vom Typ `X20CP1685`.

2. Das Modul `X20CMR100-KF1` vom Typ `X20CMR100`.

3. Das Modul `X20CS1030-KF2` vom Typ `X20CS1030`.

4. Alle IO-Module, die zuvor in der Datei `Var_Eplan.xlsx` eingetragen wurden.

5. Bei jedem Rackwechsel werden zusätzlich ein Transmitter vom Typ `X20BT9100` und ein Receiver vom Typ `X20BR9300` angelegt. Beim Wechsel von Rack 1 auf Rack 2 heißen diese beispielsweise `X20BT9100-KF99` und `X20BR9300-KF100`.

> **Wichtiger Hinweis:** Module, die weder fest in der Vorlage definiert noch in der Datei `Var_Eplan.xlsx` eingetragen sind, werden nicht automatisch erzeugt. Dazu gehören beispielsweise Spannungsversorgungsmodule (Power-Supply-Module) und vergleichbare zusätzliche Hardwarekomponenten. Solche Module müssen bei Bedarf anschließend manuell in Automation Studio ergänzt werden.
