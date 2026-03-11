# 🏗 SoftwaredatenpunktErzeuger

Der `SoftwaredatenpunktErzeuger` ist eine spezialisierte Erweiterung der Klasse `ExcelDataFrame` zur automatisierten Generierung, Transformation und Strukturierung von Software-Datenpunkten auf Basis von:

- Excel-Dateien
- Referenz-Templates
- Allgemeinen Daten
- JSON-Regelwerken (Rules Engine)

Die Klasse wird insbesondere für strukturierte SPS-/Automatisierungsprojekte verwendet.

---

# 🚀 Überblick

Die Klasse übernimmt folgende Aufgaben:

- Referenz-DataFrame aufbauen
- Gruppenbasierte Datenpunkte generieren
- Sammelstörmeldungen erzeugen
- Allgemeine Daten anhängen
- Längenberechnung von Variablen
- Sortierung nach technischen Kriterien
- Integration einer JSON-Regel-Engine

---

# 🧩 Architektur

```
ExcelDataFrame
        ↑
SoftwaredatenpunktErzeuger
        ↓
JSON Rules Engine
```

---

# ⚙ Voraussetzungen

- Python ≥ 3.10
- pandas
- openpyxl
- json_rules (eigene Regel-Engine)

```bash
pip install pandas openpyxl
```

---

# 📁 Typischer Workflow

```python
from softwaredatenpunkt_erzeuger import SoftwaredatenpunktErzeuger

generator = SoftwaredatenpunktErzeuger(
    excel_path="input.xlsx",
    rulepath="rules.json"
)

df_final = generator.baue_dataframe_mit_sw_datenpunkte(
    df_ref_path="referenz.xlsx",
    df_allgemein_path="allgemein.xlsx"
)

generator.schreibe_excel("output.xlsx")
```

---

# 🔧 Hauptmethoden

## 1️⃣ baue_dataframe_mit_sw_datenpunkte()

Zentrale Orchestrierungsmethode.

Ablauf:

1. Referenz-DataFrame aufbauen
2. Gruppenbasierte Datenpunkte generieren
3. Allgemeine Daten anhängen
4. Gruppen bestimmen
5. Sammelstörungen erzeugen
6. Finalisierung (Längen + Sortierung)
7. Bereinigung

---

## 2️⃣ Gruppenlogik

### _setze_gruppen()

Gruppierung anhand der ersten 7 Zeichen von:

```
Datenpunkte(14)
```

### hole_gruppen()

Gibt das GroupBy-Objekt zurück.

### hole_anlagen_anzahl()

Gibt die Anzahl der gebildeten Gruppen zurück.

---

## 3️⃣ Gruppenbasierte Datengenerierung

### _baue_gruppen_anhand_datenpunkte()

- Gruppiert nach `Datentyp`
- Holt Regeln aus JSON
- Prüft Bedingungen
- Führt Actions aus
- Erzeugt neue Zeilen
- Hängt sie unten an

Regelstruktur basiert auf:

```
build_group_based_datapoints
```

---

## 4️⃣ Sammelstörmeldungen

### _baue_sammelstoerungen()

Für jede gültige Gruppe wird erzeugt:

```
<DATENPUNKT>STOE100
```

Mit:

```
Datentyp = BkAl
Klartext = Sammelstoermeldung <Gruppe>
```

Folgende Gruppen werden ignoriert:

- reserve
- nan
- muss
- ust
- ""

---

## 5️⃣ Allgemeine Daten

### _baue_allgemeine_daten()

- Lädt allgemeine Excel-Datei
- Kopiert Basis-Spalten
- Überschreibt SPS-Nummern
- Modifiziert Datenpunkte(14)
- Aktualisiert Klartext bei NSx
- Hängt Daten unten an

---

## 6️⃣ Finalisierung

### _finalize_dataframe()

- Berechnet:
  - Länge Variable
  - Länge Klartext (max 42)
- Sortiert nach:

```
Rack
Modul-Nr.
IO-Nr
Anschluß
```

---

# 📊 Interne Attribute

| Attribut | Beschreibung |
|----------|-------------|
| self.df | Haupt-DataFrame |
| self.rules_engine | JSON-Regel-Engine |
| self.gruppen | GroupBy-Objekt |
| self.anlagen_anzahl | Anzahl Anlagen |

---

# 🧠 Designprinzipien

- Vererbung von ExcelDataFrame
- Zentrale DataFrame-Verwaltung
- Regelbasierte Erweiterbarkeit
- Dynamische Gruppenbildung
- Automatische Datengenerierung
- Defensive Programmierung

---

# 📌 Erweiterungsmöglichkeiten

- Logging-System
- Validierungsmechanismus
- Performance-Optimierung
- Unit Tests
- Fehlerprotokollierung
- Export in weitere Formate (CSV, JSON)

---

# 🏭 Einsatzgebiet

Geeignet für:

- SPS-Projekte
- Automatisierungstechnik
- SCADA-Datenpunktgenerierung
- Regelbasierte Datenmanipulation
- Serienerzeugung technischer Konfigurationen

---

# ⚠ Hinweise

- Alle Werte werden intern als Strings behandelt
- Regeldefinitionen müssen korrekt im JSON vorliegen
- Spaltennamen müssen exakt übereinstimmen
- Reihenfolge der Workflow-Schritte ist relevant

---

# 📄 Lizenz

Projektinterne Nutzung  
Lizenz bei Bedarf ergänzen.