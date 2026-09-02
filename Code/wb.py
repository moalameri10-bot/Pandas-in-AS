import re

from openpyxl import load_workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter


HEADER_FILL = PatternFill("solid", fgColor="FF1F4D7D")
INFO_FILL = PatternFill("solid", fgColor="FFD9D9D9")
WHITE_FILL = PatternFill("solid", fgColor="FFFFFFFF")

# Farben entsprechen den aktuell in Var_Eplan.xlsx verwendeten Farben.
# Bei bedingten Formatierungen benötigt Excel Vorder- und
# Hintergrundfarbe. Nur ``fgColor`` wird von Excel teilweise als
# schwarze beziehungsweise unsichtbare Füllung interpretiert.
PINK_FILL = PatternFill(
    fill_type="solid",
    start_color="FFFF99CC",
    end_color="FFFF99CC",
)
RED_FILL = PatternFill(
    fill_type="solid",
    start_color="FFFF0000",
    end_color="FFFF0000",
)
BLACK_FONT = Font(name="Calibri", size=10, color="FF000000")

THIN_GRAY = Side(style="thin", color="FFD9D9D9")
CELL_BORDER = Border(
    left=THIN_GRAY,
    right=THIN_GRAY,
    top=THIN_GRAY,
    bottom=THIN_GRAY,
)


def _normalize_header(value):
    """Normalisiert Zeilenumbrüche und Leerzeichen in Spaltennamen."""
    return re.sub(r"\s+", "", str(value or "")).lower()


def _header_columns(ws):
    return {
        _normalize_header(cell.value): cell.column
        for cell in ws[1]
        if cell.value is not None
    }


def _column(columns, name):
    normalized = _normalize_header(name)
    if normalized not in columns:
        raise ValueError(
            f"Spalte '{name}' fehlt für die Excel-Formatierung"
        )
    return columns[normalized]


def _add_formula_rule(ws, cell_range, formula, fill):
    ws.conditional_formatting.add(
        cell_range,
        FormulaRule(
            formula=[formula],
            fill=fill,
            font=BLACK_FONT,
        ),
    )


def _format_sheet(ws, first_column, last_column):
    """Übernimmt die grundlegende Optik der Var_Eplan.xlsx."""
    header_font = Font(
        name="Calibri",
        size=11,
        bold=True,
        color="FFFFFFFF",
    )
    info_font = Font(
        name="Calibri",
        size=10,
        bold=True,
        color="FF000000",
    )
    body_font = Font(name="Calibri", size=10, color="FF000000")
    centered = Alignment(
        horizontal="center",
        vertical="center",
        wrap_text=True,
    )
    body_alignment = Alignment(vertical="center")

    for row in ws.iter_rows(
        min_row=1,
        max_row=ws.max_row,
        min_col=first_column,
        max_col=last_column,
    ):
        for cell in row:
            cell.border = CELL_BORDER
            if cell.row == 1:
                cell.fill = HEADER_FILL
                cell.font = header_font
                cell.alignment = centered
            elif cell.row == 2:
                cell.fill = INFO_FILL
                cell.font = info_font
                cell.alignment = centered
            else:
                cell.fill = WHITE_FILL
                cell.font = body_font
                cell.alignment = body_alignment

    ws.row_dimensions[1].height = 42
    ws.row_dimensions[2].height = 24
    for row_number in range(3, ws.max_row + 1):
        ws.row_dimensions[row_number].height = 18

    for column_number in range(1, last_column + 1):
        letter = get_column_letter(column_number)
        values = [
            str(ws.cell(row=row, column=column_number).value or "")
            for row in range(1, ws.max_row + 1)
        ]
        longest = max((len(value) for value in values), default=0)

        # Leere Abstandsspalten schmal lassen, Datenspalten begrenzen.
        if not any(values):
            ws.column_dimensions[letter].width = 3
        else:
            ws.column_dimensions[letter].width = min(
                max(longest + 2, 10),
                42,
            )


def _add_conditional_formatting(ws, columns, last_row):
    """Legt alle fachlichen Prüf- und Reservefarben neu an."""
    # Ein erneuter Aufruf darf keine doppelten Regeln erzeugen.
    ws.conditional_formatting._cf_rules.clear()

    if last_row < 3:
        return

    datapoint = _column(columns, "Datenpunkte(14)")
    description = _column(columns, "Klartext(maximal 42 Zeichen)")
    datatype = _column(columns, "Datentyp")
    unit = _column(columns, "Einheit")
    decimal_position = _column(columns, "Komma-position")
    minimum = _column(columns, "AP/SWmin")
    maximum = _column(columns, "AP/SWmax")
    automatik =_column(columns, "SWaut")
    io_type = _column(columns, "Typ")
    signal_type = _column(columns, "Signal-art")

    dp = get_column_letter(datapoint)
    desc = get_column_letter(description)
    dtype = get_column_letter(datatype)
    unit_letter = get_column_letter(unit)
    decimal = get_column_letter(decimal_position)
    minimum_letter = get_column_letter(minimum)
    maximum_letter = get_column_letter(maximum)
    aut = get_column_letter(automatik)
    io_type_letter = get_column_letter(io_type)
    signal = get_column_letter(signal_type)

    # Reserve in Datenpunkt und Klartext rosa markieren.
    _add_formula_rule(
        ws,
        f"{dp}3:{desc}{last_row}",
        f'=${dp}3="Reserve"',
        PINK_FILL,
    )

    # Vorhandener Datenpunkt benötigt einen Datentyp.
    _add_formula_rule(
        ws,
        f"{dtype}3:{dtype}{last_row}",
        f'=AND(${dp}3<>"",${dp}3<>"Reserve",${dtype}3="")',
        PINK_FILL,
    )

    analog_condition = (
        f'OR(${io_type_letter}3="AI",'
        f'${io_type_letter}3="AO",'
        f'${io_type_letter}3="AT")'
    )
    valid_datapoint = (
        f'${dp}3<>"",${dp}3<>"Reserve"'
    )

    # Analoge und Temperaturpunkte benötigen Einheit, Kommaposition
    # und Signalart.
    for letter in (unit_letter, decimal, signal):
        _add_formula_rule(
            ws,
            f"{letter}3:{letter}{last_row}",
            f'=AND({analog_condition},{valid_datapoint},${letter}3="")',
            RED_FILL,
        )

    # Bei skalierten Analogsignalen sind außerdem SW-Min und SW-Max
    # Pflicht. Leerzeichen in der Signalart werden dabei ignoriert.
    scaled_signal = (
        f'OR(SUBSTITUTE(${signal}3," ","")="2-10V",'
        f'SUBSTITUTE(${signal}3," ","")="4-20mA")'
    )
    for letter in (minimum_letter, maximum_letter):
        _add_formula_rule(
            ws,
            f"{letter}3:{letter}{last_row}",
            f'=AND({scaled_signal},{valid_datapoint},${letter}3="")',
            RED_FILL,
        )


def build_ws(excel_path):
    """Formatiert die erzeugte DP-Liste analog zur Var_Eplan.xlsx."""
    workbook = load_workbook(excel_path)
    worksheet = workbook.active

    # Die frühere Ausgabe enthielt eine verbundene Zelle in Zeile 2.
    # Var_Eplan.xlsx verwendet stattdessen einzelne Spalten.
    for merged_range in list(worksheet.merged_cells.ranges):
        worksheet.unmerge_cells(str(merged_range))

    columns = _header_columns(worksheet)
    populated_columns = [
        cell.column
        for cell in worksheet[1]
        if cell.value is not None
    ]
    if not populated_columns:
        workbook.save(excel_path)
        return

    first_column = min(populated_columns)
    last_column = max(populated_columns)

    _format_sheet(worksheet, first_column, last_column)
    _add_conditional_formatting(
        worksheet,
        columns,
        worksheet.max_row,
    )

    worksheet.auto_filter.ref = (
        f"{get_column_letter(first_column)}1:"
        f"{get_column_letter(last_column)}{worksheet.max_row}"
    )
    worksheet.freeze_panes = "A3"
    worksheet.sheet_view.showGridLines = False

    workbook.save(excel_path)
