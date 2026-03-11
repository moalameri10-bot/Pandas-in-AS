# 🔧 B_und_R_LD – Ladder Diagram Generator

Die Klasse `B_und_R_LD` erweitert `SoftwaredatenpunktErzeuger` und dient zur automatisierten Erzeugung von Ladder-Diagrammen (KOP) auf Basis von:

- Excel-Daten
- Referenz-Templates
- JSON-Regelwerken
- XML-Strukturverarbeitung

Sie kombiniert Datenpunktgenerierung mit regelbasierter Funktionszuordnung und XML-Netzwerkerstellung.

---

# 🏗 Architektur

```
ExcelDataFrame
        ↑
SoftwaredatenpunktErzeuger
        ↑
B_und_R_LD
        ↓
JSON Rules Engine
        ↓
XMLVerarbeitung
```

---

# 🚀 Zweck der Klasse

Die Klasse übernimmt:

- Aufbau eines strukturierten Software-Datenpunkt-DataFrames
- Gruppenbildung nach Anlagen
- Regelbasierte Modifikation von Datentypen
- Sollwert-Anpassung (SWmin / SWmax mit Komma-Logik)
- Bestimmung der Signalart
- Erstellung von Baustein-Kommentaren
- Generierung von RMV- / LFZ-Texten
- Typ-Tracking pro Rack
- Aufruf KOP-Funktionsgeneratoren
- XML-Netzwerk-Erzeugung

---

# ⚙ Voraussetzungen

- Python ≥ 3.10
- pandas
- openpyxl
- json_rules
- XMLVerarbeitung

---

# 📁 Typischer Workflow

```python
ld = B_und_R_LD(
    excel_path="input.xlsx",
    rulepath="rules.json",
    df_ref_path="referenz.xlsx",
    df_allgemein_path="allgemein.xlsx"
)

ld.setze_funk_dict({
    "BkAp": (funktion_ap, ["datenpunkt", "klarterxtganz"]),
    "BkAl": (funktion_al, ["datenpunkt"]),
})

for name in ld.hole_gruppen():
    gruppenname = ld.baue_gruppen(name)
    gruppe = ld.gruppen.get_group(name)

    for _, zeile in gruppe.iterrows():
        ld.baue_laddar_diagramm(zeile)

xml_output = ld.hole_networks()
```

---

# 🧠 Interne Logik

## 1️⃣ DataFrame-Aufbau

Bereits im Konstruktor:

```
self.df = self.baue_dataframe_mit_sw_datenpunkte(...)
```

Der vollständige Software-Datenpunkt-Workflow läuft automatisch beim Initialisieren.

---

## 2️⃣ Gruppenverarbeitung

### baue_gruppen(name)

- Holt Gruppe
- Sortiert nach Modul-Nr. & IO-Nr.
- Verschiebt BkZl ans Ende
- Initialisiert XML-Netzwerk
- Gibt bereinigten Gruppennamen zurück

---

## 3️⃣ Ladder-Verarbeitung pro Zeile

### baue_laddar_diagramm(zeile)

Pipeline:

1. Reset current_args
2. Zeile setzen
3. Sollwerte bearbeiten
4. Signalart bestimmen
5. Kommentar erzeugen
6. RMV & LFZ bestimmen
7. Typ-Flag erzeugen
8. Regelprüfung spezifischer Typ
9. KOP-Funktion aufrufen

---

# 📊 current_args Struktur

```python
{
    "klarterxtganz": None,
    "datenpunkt": None,
    "networks": XML Element,
    "signal_art_typ": 0,
    "swmin_neu": 0,
    "swmax_neu": 0,
    "klappe_art": None,
    "bm": 0,
    "rmv": 0,
    "ist_wert": 0,
    "sm_almk": 0,
    "typ_flag": [],
    "constantermv": "BITTE BESCHALTEN",
    "constantelfz": "BITTE BESCHALTEN"
}
```

Dieses Dictionary wird dynamisch durch Regeln erweitert.

---

# 🔢 Sollwert-Logik

Falls Komma-Position gesetzt:

```
neuer_Wert = Originalwert * (10 ** Komma)
```

Beispiel:

```
SWmin = 25
Komma = 1
→ 250
```

---

# 📡 Signalart-Erkennung

Erkennung anhand:

- PT100
- 0-10V / 0-20mA
- 2-10V / 4-20mA

Sonderregel:
Wenn Signalart 1 oder 2 und Datentyp BkAp → Datentyp wird zu BkApOhDB

---

# 🏷 Typ-Flag-Logik

Bei Typwechsel wird erzeugt:

```
<typ>_Rack<counter>
```

Beispiel:

```
AI_Rack1
DO_Rack2
```

---

# 🔄 Regel-Engine Integration

Verwendete Regelmethoden:

- build_group_based_datapoints
- baustein_kommentar
- ueberpruefung_spezifische_typ

Die JSON-Regeln können:

- Flags setzen
- Datentyp modifizieren
- Konstanten setzen
- Else-Aktionen definieren

---

# 🔌 Funktions-Mapping

Über `setze_funk_dict()` werden Datentypen mit Funktionen verknüpft:

```python
{
    "BkAp": (funktion, ["datenpunkt", "swmin_neu"]),
}
```

Nur definierte Parameter werden an die Funktion übergeben.

---

# 📄 XML-Erzeugung

- `_setze_networks()` erzeugt neues `<networks>` Element
- Jede KOP-Funktion schreibt in `self.xml.element`
- `hole_networks()` gibt XML als String zurück

---

# 🏭 Einsatzgebiet

Geeignet für:

- B&R Automatisierungsprojekte
- Ladder-Logik-Generierung
- SPS-Software-Erstellung
- Regelbasierte Konfigurationsgeneratoren
- Automatische XML-Projekterstellung

---

# ⚠ Hinweise

- Reihenfolge der Pipeline ist kritisch
- JSON-Regeln müssen konsistent sein
- Funktionsdictionary muss korrekt gesetzt sein
- current_args wird bei jeder Zeile zurückgesetzt

---

# 📌 Erweiterungsmöglichkeiten

- Logging-System
- Fehlerprotokollierung
- Performance-Optimierung
- Unit-Tests
- Typisierung aller XML-Elemente
- Visuelle Diagramm-Generierung

---

# 📄 Lizenz

Projektinterne Nutzung  
Lizenz bei Bedarf ergänzen.