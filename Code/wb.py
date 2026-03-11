from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter

def build_ws(excel_path):
    """
    Formatiert eine Excel-Datei: passt Spaltenbreiten an, färbt Kopfzeile,
    markiert spezielle Zellen und richtet Autofilter ein.
    """
    # Workbook laden und aktives Worksheet auswählen
    wb = load_workbook(excel_path)
    ws = wb.active
    
    # Verschiedene Füllfarben für die Zellformatierung definieren
    grau = PatternFill(start_color="C0C0C0", end_color="C0C0C0", fill_type="solid")
    gelb = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
    rot = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
    gruen = PatternFill(start_color="47D359", end_color="47D359", fill_type="solid")
    lila = PatternFill(start_color="FF99CC", end_color="FF99CC", fill_type="solid")
    
    # ========================================================================
    # 1. Spaltenbreite automatisch anhand des längsten Inhalts setzen
    # ========================================================================
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)  # Spaltenbuchstabe ermitteln
        
        for cell in col:
            if cell.value:
                # Länge des Zellwerts berechnen
                cell_length = len(str(cell.value))
                if cell_length > max_length:
                    max_length = cell_length
        
        # Spaltenbreite setzen mit kleinem Padding (2 Zeichen extra)
        ws.column_dimensions[col_letter].width = max_length + 2

    # ========================================================================
    # 2. Kopfzeile (D1:AJ1) grau einfärben
    # ========================================================================
    for row in ws["D1:AJ1"]:
        for cell in row:
            cell.fill = grau
    
    # ========================================================================
    # 3. Bedingte Formatierung (momentan auskommentiert)
    # ========================================================================
    # Folgende Zellbereiche könnten zusätzlich coloriert werden:
    # - Grüne Zellen: Eingabefelder
    # - Gelbe Zellen: berechnete Felder
    # - Rote Zellen: Fehlerfelder
    
    """
    for row in ws["D2:G2"] + ws["K2:K2"] + ws["W2:W2"] + ws["Z2:Z2"]+ ws["AE2:AK2"]:
        for cell in row:
            cell.fill = gruen
    
    for row in ws["L2:S2"] + ws["AD2:AD2"]:
        for cell in row:
            cell.fill = gelb

    for row in ws["B2:B2"] + ws["H2:J2"] + ws["T2:V2"] + ws["X2:Y2"]+ ws["AB2:AC2"]:
        for cell in row:
            cell.fill = rot
    """
    
    # ========================================================================
    # 4. Alle Zellen mit dem Text "Reserve" lila färben
    # ========================================================================
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
        for cell in row:
            if cell.value == "Reserve":   # exakte Übereinstimmung
                cell.fill = lila  
    
    # ========================================================================
    # 5. Autofilter einrichten
    # ========================================================================
    start_col = 9    # Spalte I (9. Spalte)
    end_col   = 36   # Spalte AJ (36. Spalte)
    max_row   = ws.max_row  # bis zur letzten Zeile mit Daten

    # Autofilter auf den angegebenen Bereich anwenden
    ws.auto_filter.ref = f"{get_column_letter(start_col)}1:{get_column_letter(end_col)}{max_row}"
    
    # ========================================================================
    # 6. Zellen K2:Q2 zusammenführen
    # ========================================================================
    ws.merge_cells("K2:Q2")
    
    # ========================================================================
    # 7. Änderungen speichern
    # ========================================================================
    wb.save(excel_path)

