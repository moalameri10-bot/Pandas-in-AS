# 📊 ExcelDataFrame

Eine modulare Python-Klasse zur strukturierten Verarbeitung, Bereinigung, Transformation und Manipulation von Excel-Dateien auf Basis von **pandas**.

Die Klasse kapselt typische Excel-Workflows wie:

- Einlesen & Schreiben von Excel-Dateien
- Datenbereinigung
- Umlautersetzung
- Referenzbasiertes Spalten-Mapping
- Sortierung & Gruppierung
- Spaltenkopieren mit intelligenter Logik
- Zeilen anhängen
- Längenberechnung von Spalten
- Erkennung von Wertwechseln

---

## 🚀 Installation

### Voraussetzungen

- Python ≥ 3.10
- pandas
- openpyxl

```bash
pip install pandas openpyxl
```

---

## 🏗️ Verwendung

### 1️⃣ Excel-Datei laden

```python
from excel_dataframe import ExcelDataFrame

excel = ExcelDataFrame("input.xlsx")
df = excel.hole_dataframe()
```

Optional kann das automatische Einlesen deaktiviert werden:

```python
excel = ExcelDataFrame("input.xlsx", read=False)
```

---

### 2️⃣ Excel-Datei schreiben

```python
excel.schreibe_excel("output.xlsx")
```

---

## 🧹 Datenbereinigung

Beim Einlesen wird automatisch:

- Whitespace aus Spaltennamen entfernt
- `\n` aus Spaltennamen entfernt
- Leere Zeilen entfernt
- `NaN` → `""` konvertiert
- Alle Werte in `str` konvertiert
- Whitespaces in Zellen entfernt
- Deutsche Umlaute ersetzt

---

## 🔤 Umlautersetzung

Automatische Ersetzung:

| Zeichen | Ersetzung |
|----------|-----------|
| ä | ae |
| ö | oe |
| ü | ue |
| Ä | Ae |
| Ö | Oe |
| Ü | Ue |
| ß | ss |

Optional auch nur für bestimmte Spalten:

```python
df = excel.ersetze_umlaute_in_dataframe(df, columns=["Name"])
```

---

## 🔁 Referenz-DataFrame aufbauen

Erzeugt ein neues DataFrame basierend auf einer Referenz-Excel-Datei.  
Nur Spalten aus der Referenz werden übernommen.

```python
excel.baue_referenzierte_dataframe("reference.xlsx")
```

Nicht vorhandene Spalten werden automatisch leer gesetzt.

---

## 🔢 Sortieren

```python
excel.sortiere_aufsteigend(by="SpalteA", df=df)
```

Mehrere Spalten:

```python
excel.sortiere_aufsteigend(by=["SpalteA", "SpalteB"], df=df)
```

Optional können die ersten Zeilen vom Sortieren ausgeschlossen werden:

```python
excel.sortiere_aufsteigend(by="SpalteA", df=df, keep_first_rows=2)
```

---

## 👥 Gruppieren

```python
gruppen = excel.gruppiere_nach("Kategorie")
```

---

## 📋 Spalten kopieren (intelligent)

Kopiert Spalten zwischen zwei DataFrames mit:

- Start-Offset
- automatischer Wiederholung letzter Werte
- optional nur wenn Ziel leer ist

```python
excel.kopiere_spalten_zwischen(
    target_df=df_target,
    source_df=df_source,
    columns=["ID", "Typ"],
    start_row=1,
    only_if_empty=True
)
```

---

## ➕ Zeilen anhängen

```python
excel.haenge_zeilen_an([
    {"Name": "Max", "Wert": "100"},
    {"Name": "Anna", "Wert": "200"}
])
```

---

## 📏 Spaltenlänge berechnen

Berechnet die String-Länge einer Spalte und schreibt sie in eine Zielspalte:

```python
excel.berechne_spalten_laenge(
    source_column="Name",
    target_column="Laenge",
    max_length=20,
    start_row=0
)
```

---

## 🔍 Erstes Vorkommen erkennen

Erkennt Zeilen, bei denen sich der Wert gegenüber der vorherigen Zeile ändert:

```python
df_changes = excel.erkenne_erstes_vorkommen("Kategorie")
```

Optional nur Indizes zurückgeben:

```python
indices = excel.erkenne_erstes_vorkommen("Kategorie", return_indices=True)
```

---

## 🔧 Hilfsmethoden

### Konvertierung zu Zahl

```python
ExcelDataFrame.konvertiere_zu_zahl(series)
```

### Konvertierung zu String

```python
excel.konvertiere_zu_string(block)
```

---

# 🧠 Design-Philosophie

Die Klasse verfolgt folgende Prinzipien:

- ✔ Zentrale Datenhaltung über `self.df`
- ✔ Defensive Programmierung (Validierungsprüfungen)
- ✔ Immutable-Operationen über `.copy()`
- ✔ Typensicherheit (Type Hints)
- ✔ Wiederverwendbarkeit
- ✔ Erweiterbarkeit für Regel-Engines (`rulepath` vorbereitet)

---

# ⚠ Hinweise

- Alle Daten werden intern als `str` gespeichert.
- Numerische Sortierung erfolgt explizit über `konvertiere_zu_zahl`.
- Die Methode `sortiere_aufsteigend` sollte ggf. um ein `return df` ergänzt werden (derzeit keine Rückgabe).

---

# 📌 Erweiterungsmöglichkeiten

- Logging-System
- Validierungs-Engine
- Regelbasierte Transformation
- Performance-Optimierung bei großen Dateien
- Unit-Tests (pytest)

---

# 📄 Lizenz

Interne Nutzung / Projektbezogen.  
Lizenz nach Bedarf ergänzen.
