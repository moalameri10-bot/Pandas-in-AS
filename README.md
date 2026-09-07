# Pandas-in-AS

Dieses Programm verarbeitet Datenpunkte und erzeugt daraus die benötigten Importdateien für Automation Studio.

> **Wichtiger Hinweis:** Die gesamte Ordner- und Dateistruktur dieses Projekts muss unverändert bleiben. Ordner und Dateien dürfen weder umbenannt noch verschoben oder gelöscht werden. Änderungen an den Namen oder Pfaden können dazu führen, dass das Programm benötigte Vorlagen, Regeln oder Module nicht mehr findet und die Generierung fehlschlägt. Die einzige Ausnahme ist der Ordner `SPS_Import_Dateien`: Dieser muss vor jeder neuen Generierung vollständig gelöscht werden und wird vom Programm anschließend neu erstellt.

## Vorbereitung und Ausführung

1. Die zu verarbeitenden Daten müssen in die Datei `Var_Eplan.xlsx` im Ordner `Datenpunktliste_von_Programmierung` kopiert werden. Dabei sind besonders die rot markierten Zellen zu beachten: Sie weisen entweder auf eine falsche Zuordnung oder auf fehlende Informationen hin. Diese Fehler müssen vor der Ausführung geprüft und korrigiert werden.

2. Falls weitere allgemeine Datenpunkte benötigt werden oder vorhandene allgemeine Datenpunkte entfallen sollen, kann die Datei `Allgemein.xlsx` im Ordner `Data` entsprechend angepasst werden. Vor jeder Änderung muss unbedingt eine Sicherungskopie der bereits vorhandenen Datei angelegt werden, damit der ursprüngliche Stand bei Bedarf wiederhergestellt werden kann.

3. Nach dem Einfügen und Prüfen der Daten müssen alle Excel-Dateien des Projekts gespeichert und vollständig geschlossen werden. Während der Generierung darf keine zum Projekt gehörende Excel-Datei geöffnet sein, da dies zu einem Berechtigungsfehler führen kann. Erst danach darf das Programm ausgeführt werden.

4. Vor dem Start des Programms muss der komplette Ordner `SPS_Import_Dateien` gelöscht werden. Dadurch wird verhindert, dass Dateien aus einer vorherigen Generierung erhalten bleiben und mit den neuen Ergebnissen vermischt werden.

5. Für die normale Generierung muss die EXE-Datei im Ordner `ausführbare_Datei` gestartet werden.

6. Nach einer fehlerfreien Generierung befinden sich alle für den Import in Automation Studio benötigten Dateien im neu erstellten Ordner `SPS_Import_Dateien`.

> **Hinweis für die Entwicklung:** Die Datei `build_exe.bat` im Projektordner wird für die normale Generierung nicht benötigt. Sie dient ausschließlich dazu, nach Änderungen am Programmcode eine neue ausführbare EXE-Datei zu erstellen.

## Klappenvarianten

Für Datenpunkte mit Datentyp `BkSbKl` wird die LD-Variante automatisch anhand der zugehörigen Meldungen ausgewählt:

| Vorhandene Meldungen | Variante | Beschaltung |
| --- | --- | --- |
| Keine zugehörige `BMxx`-Meldung | `BkSbKlOhBM` | Rückmeldungen über den eigenen Ausgang `S1`, Laufzeit `0`, ohne `BkAl`. |
| `BMxx` vorhanden, `OExx` fehlt | `BkSbKlOhOe` | Zwei BM-Rückmeldungen, konfigurierte Laufzeit direkt an `Lfz`, `Rmv` direkt an `BkAl`. |
| `BMxx` und `OExx` vorhanden | `BkSbKl` | Bestehende Variante mit örtlicher Meldung. |

Bei `BkSbKlOhOe` verwendet `Rmg1` die BM-Nummer des SB-Datenpunkts und `Rmg0` die folgende BM-Nummer. Fehlt die zugehörige `SBxR`-Meldung, bleibt der Alarmbaustein wie bisher mit `BITTE BESCHALTEN` gekennzeichnet.

## Import in Automation Studio

> **Empfehlung:** Das Automation-Studio-Projekt sollte während des Kopierens oder Ersetzens der erzeugten Dateien vollständig geschlossen sein. Dadurch werden Dateisperren, unvollständige Aktualisierungen und der mögliche Verlust noch nicht gespeicherter Änderungen vermieden. Das Projekt sollte erst nach Abschluss aller Kopiervorgänge wieder in Automation Studio geöffnet werden.

Die folgenden Importanleitungen sind in zwei Fälle unterteilt:

- neu angelegte Automation-Studio-Projekte;
- bereits bearbeitete Automation-Studio-Projekte.

### 1. Neu angelegte Projekte

#### Hardwarekonfiguration

Die generierte Datei `Hardware.hw` aus dem Ordner `SPS_Import_Dateien/HW_konfiguration` muss in den Automation-Studio-Projektordner `Physical/BkNG` kopiert werden. Eine dort bereits vorhandene Datei muss ersetzt werden.

Die Datei `Hardware.hw` enthält die verwendete Hardwarekonfiguration. Folgende Module werden angelegt:

1. Die Steuerung `PLC1` vom Typ `X20CP1685`.

2. Das Modul `X20CMR100-KF1` vom Typ `X20CMR100`.

3. Das Modul `X20CS1030-KF2` vom Typ `X20CS1030`.

4. Alle IO-Module, die zuvor in der Datei `Var_Eplan.xlsx` eingetragen wurden.

5. Bei jedem Rackwechsel werden zusätzlich ein Transmitter vom Typ `X20BT9100` und ein Receiver vom Typ `X20BR9300` angelegt. Beim Wechsel von Rack 1 auf Rack 2 heißen diese beispielsweise `X20BT9100-KF99` und `X20BR9300-KF100`.

Die analogen IO-Karten und die Temperaturkarten werden anhand der Angaben aus `Var_Eplan.xlsx` kanalweise konfiguriert:

- Analoge Kanäle werden je nach eingetragener Signalart auf `0–10 V` oder `0–20 mA` eingestellt.
- Kanäle von Temperaturkarten werden für die Temperaturmessung mit `PT100` konfiguriert.
- Als Reserve gekennzeichnete Kanäle einer Temperaturkarte werden ausgeschaltet (`off`).

> **Wichtiger Hinweis:** Module, die weder fest in der Vorlage definiert noch in der Datei `Var_Eplan.xlsx` eingetragen sind, werden nicht automatisch erzeugt. Dazu gehören beispielsweise Spannungsversorgungsmodule (Power-Supply-Module) und vergleichbare zusätzliche Hardwarekomponenten. Solche Module müssen anschließend manuell in Automation Studio ergänzt werden.

#### Task-Zuweisung

Die generierte Datei `Cpu.sw` aus dem Ordner `SPS_Import_Dateien/Task_Zuweissung` muss in den Automation-Studio-Projektordner `Physical/BkNG/PLC1` kopiert werden. Eine dort bereits vorhandene Datei muss ersetzt werden.

Für jede in der Datenpunktliste erkannte Anlage wird außerdem ein eigener Anlagenordner im Hardwareordner des erzeugten Projekts angelegt. Jede erkannte Anlage wird in der Datei `Cpu.sw` als Task unter der Taskklasse `<TaskClass Name="Cyclic#5">` registriert.

#### I/O-Mapping und I/O-Monitoring

Der Ordner `SPS_Import_Dateien/IO_folder` enthält die erzeugten Dateien `IoMap.iom` und `Main.c`.

Die Datei `IoMap.iom` muss in den Automation-Studio-Projektordner `Physical/BkNG/PLC1` kopiert werden. Eine dort bereits vorhandene `IoMap.iom` kann bei einem neu angelegten Projekt ersetzt werden.

Die Datei `Main.c` muss in den Automation-Studio-Projektordner `Logical/Anwendung/IOMON` kopiert werden. Eine dort bereits vorhandene `Main.c` kann bei einem neu angelegten Projekt ersetzt werden.

Im selben Ordner `Logical/Anwendung/IOMON` befindet sich außerdem die Datei `Variables.var`. Darin muss die konstante Variable `InstanceCount` auf die Gesamtzahl der vorhandenen und in `Main.c` überwachten Module gesetzt werden.

> **Wichtig:** Neu angelegte IO-Karten müssen sowohl in `IoMap.iom` als auch in `Main.c` berücksichtigt werden. In der Physical View müssen die Karten zusätzlich den in `IoMap.iom` aufgeführten Prozessvariablen zugeordnet werden. Diese Zuordnung erfolgt nicht vollständig automatisch.

#### SAST

Die Dateien `SAST.var` und `SASTCyclic.st` aus dem Ordner `SPS_Import_Dateien/SAST` müssen in den Automation-Studio-Projektordner `Logical/Anwendung/SAST` kopiert werden. Dort bereits vorhandene Dateien können bei einem neu angelegten Projekt ersetzt werden.

#### SASTBK

Die Datei `Cyclic.ld` aus dem Ordner `SPS_Import_Dateien/SASTBK` muss in den Automation-Studio-Projektordner `Logical/Anwendung/SASTBk` kopiert werden. Eine dort bereits vorhandene `Cyclic.ld` kann bei einem neu angelegten Projekt ersetzt werden.

#### Globale Variablen

Die erzeugte Datei `Global.var` muss bei einem neu angelegten Projekt vollständig in den Automation-Studio-Projektordner `Logical` kopiert werden. Eine dort bereits vorhandene `Global.var` kann ersetzt werden.

#### Anlagenprogramme im Hardwareordner

Der erzeugte Ordner `SPS_Import_Dateien/Hardware` muss bei einem neu angelegten Projekt vollständig in den Automation-Studio-Projektordner `Logical/Anwendung` kopiert werden. Ein dort bereits vorhandener Ordner `Hardware` kann ersetzt werden.

Die Datei `Package.pkg` aus dem erzeugten Hardwareordner muss zusätzlich in den Automation-Studio-Projektordner `Logical/Anwendung` kopiert werden. Eine dort bereits vorhandene `Package.pkg` kann ersetzt werden.

### 2. Bereits bearbeitete Projekte

Bei bereits bearbeiteten Projekten können die vorhandenen Dateien manuelle Änderungen enthalten. Deshalb sollte vor jedem Ersetzen eine Sicherung des Automation-Studio-Projekts angelegt werden.

#### Hardwarekonfiguration

Die Datei `Hardware.hw` aus `SPS_Import_Dateien/HW_konfiguration` ist für den Ordner `Physical/BkNG` vorgesehen. Beim Ersetzen der vorhandenen Datei gehen manuell angelegte oder geänderte Hardwaremodule verloren. Vor dem Ersetzen muss daher geprüft werden, ob solche Änderungen weiterhin benötigt werden. Nicht automatisch erzeugte Module, beispielsweise Spannungsversorgungsmodule, müssen anschließend wieder manuell ergänzt werden.

#### Task-Zuweisung

Bei bereits bearbeiteten Projekten wird empfohlen, die vorhandene `Cpu.sw` nicht vollständig zu ersetzen. Stattdessen sollten sowohl die vorhandene Datei aus `Physical/BkNG/PLC1` als auch die neu erzeugte Datei aus `SPS_Import_Dateien/Task_Zuweissung` geöffnet werden.

Aus der neu erzeugten Datei müssen anschließend die neuen `<Task ... />`-Elemente innerhalb von `<TaskClass Name="Cyclic#5">` in denselben Abschnitt der vorhandenen Datei kopiert werden. Bereits vorhandene Task-Einträge dürfen dabei nicht überschrieben oder doppelt eingefügt werden.

Alternativ können die erkannten Anlagen auch direkt in Automation Studio manuell der Taskklasse `Cyclic#5` zugewiesen werden. Bei wenigen Änderungen ist dieses Vorgehen möglicherweise einfacher und sicherer.

#### I/O-Mapping und I/O-Monitoring

Bei einem bereits bearbeiteten Projekt muss vor dem Ersetzen geprüft werden, ob die vorhandenen Dateien `IoMap.iom` und `Main.c` manuelle Anpassungen enthalten.

- Ziel der Datei `IoMap.iom`: `Physical/BkNG/PLC1`
- Ziel der Datei `Main.c`: `Logical/Anwendung/IOMON`

Enthalten die vorhandenen Dateien bereits projektspezifische Änderungen, sollten die neuen Einträge aus den erzeugten Dateien manuell übernommen werden. Dadurch bleiben bestehende Zuordnungen und ergänzter Programmcode erhalten. Neu angelegte IO-Karten müssen dabei sowohl in `IoMap.iom` als auch in `Main.c` ergänzt werden. Anschließend müssen diese Karten in der Physical View noch den entsprechenden Einträgen der `IoMap.iom` zugeordnet werden.

Zusätzlich muss in `Logical/Anwendung/IOMON/Variables.var` die konstante Variable `InstanceCount` geprüft und auf die Gesamtzahl der vorhandenen und in `Main.c` überwachten Module angepasst werden.

#### SAST

Die Dateien `SAST.var` und `SASTCyclic.st` aus `SPS_Import_Dateien/SAST` sind für den Automation-Studio-Projektordner `Logical/Anwendung/SAST` vorgesehen. Vor dem Ersetzen muss geprüft werden, ob die vorhandenen Dateien manuelle oder projektspezifische Änderungen enthalten. Falls solche Änderungen vorhanden sind, sollten die neu erzeugten Variablen und Programminhalte manuell in die bestehenden Dateien übernommen werden.

#### SASTBK

Die Datei `Cyclic.ld` aus `SPS_Import_Dateien/SASTBK` ist für den Automation-Studio-Projektordner `Logical/Anwendung/SASTBk` vorgesehen. Vor dem Ersetzen muss geprüft werden, ob die vorhandene Datei manuelle oder projektspezifische Änderungen enthält. Falls solche Änderungen vorhanden sind, sollten die neu erzeugten Netzwerke manuell in die bestehende `Cyclic.ld` übernommen werden.

#### Globale Variablen

Bei einem bereits bearbeiteten Projekt sollte die vorhandene `Global.var` im Automation-Studio-Projektordner `Logical` nicht vollständig ersetzt werden. Die globalen Variablen sind in der erzeugten Datei nach Anlagen unterteilt. Dadurch ist erkennbar, zu welcher Anlage die neu erzeugten Datenpunkte gehören.

Die neuen globalen Variablen müssen aus der erzeugten `Global.var` kopiert und im passenden Anlagenabschnitt der bereits vorhandenen `Global.var` eingefügt werden. So bleiben bestehende Variablen und manuelle Ergänzungen erhalten.

#### Anlagenprogramme im Hardwareordner

Bei einem bereits bearbeiteten Projekt darf der vorhandene Ordner `Logical/Anwendung/Hardware` nicht vollständig ersetzt werden. Aus `SPS_Import_Dateien/Hardware` sollen nur die Ordner der Anlagen kopiert werden, die von den Änderungen betroffen sind. Die entsprechenden Anlagenordner im Automation-Studio-Projektordner `Logical/Anwendung/Hardware` können anschließend ersetzt werden.

Zusätzlich muss die erzeugte Datei `Package.pkg` in den Automation-Studio-Projektordner `Logical/Anwendung` kopiert und die dort vorhandene `Package.pkg` ersetzt werden. Vorher sollte geprüft werden, ob die vorhandene Datei manuelle oder projektspezifische Einträge enthält.

## Datenpunktübersicht

Die abschließend erzeugte Datei `DP_Liste.xlsx` befindet sich im Ordner `SPS_Import_Dateien/Datenpunktliste`. Sie dient als vollständige Übersicht und enthält:

- die Hardware-Datenpunkte;
- die ergänzten Software-Datenpunkte;
- die Sammelstörungen;
- die allgemeinen Datenpunkte.

Die `DP_Liste.xlsx` dient zur Kontrolle und weiteren Dokumentation der verarbeiteten Datenpunkte. Sie muss nicht in Automation Studio importiert werden.
