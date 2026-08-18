from decimal import Decimal, InvalidOperation

import pandas as pd


class DataValidationError(ValueError):
    """Enthält alle gefundenen fachlichen Fehler der Datenpunktliste."""

    def __init__(self, errors):
        self.errors = errors
        details = "\n".join(f"- {error}" for error in errors)
        super().__init__(
            f"Datenpunktliste enthält {len(errors)} Fehler:\n{details}"
        )


class DataValidator:
    """Prüft die fachlichen Pflichtfelder vor der Dateigenerierung."""

    REQUIRED_COLUMNS = {
        "Werk",
        "SPS-Nr.",
        "Geb.Nr.",
        "Datenpunkte(14)",
        "Datentyp",
        "Einheit",
        "Komma-position",
        "Karte",
        "Typ",
        "Rack",
        "Modul-Nr.",
        "IO-Nr",
        "Signal-art",
    }
    EMPTY_VALUES = {"", "nan"}
    IGNORED_DATAPOINTS = {"", "nan", "reserve", "muss"}
    ANALOG_TYPES = {"AI", "AO", "AT"}

    @staticmethod
    def _text(value):
        return str(value).strip()

    @classmethod
    def _is_empty(cls, value):
        return cls._text(value).lower() in cls.EMPTY_VALUES

    @classmethod
    def _is_active_row(cls, row):
        return cls._text(row["Datenpunkte(14)"]).lower() not in cls.IGNORED_DATAPOINTS

    @classmethod
    def _has_hardware(cls, row):
        return cls._text(row["Karte"]).lower() not in {
            "", "0", "nan", "reserve", "muss"
        }

    @classmethod
    def _row_label(cls, index, row, source_excel_rows=None):
        datapoint = cls._text(row.get("Datenpunkte(14)", "")) or "ohne Datenpunkt"
        source_rows = (source_excel_rows or {}).get(datapoint, [])
        if source_rows:
            row_text = ", ".join(str(number) for number in source_rows)
            prefix = "Excel-Zeile" if len(source_rows) == 1 else "Excel-Zeilen"
            return f"{prefix} {row_text} ({datapoint})"
        return f"erzeugte Zeile {index} ({datapoint})"

    @classmethod
    def _is_integer_value(cls, value):
        text = cls._text(value)
        if cls._is_empty(text):
            return False
        try:
            number = Decimal(text.replace(",", "."))
        except InvalidOperation:
            return False
        return number.is_finite() and number == number.to_integral_value()

    def validate(self, df, source_excel_rows=None):
        missing = sorted(self.REQUIRED_COLUMNS.difference(df.columns))
        if missing:
            raise DataValidationError([
                f"Pflichtspalte fehlt: {column}" for column in missing
            ])

        errors = []
        active_rows = []

        for index, row in df.iterrows():
            if not self._is_active_row(row):
                continue

            active_rows.append((index, row))
            label = self._row_label(index, row, source_excel_rows)

            if self._is_empty(row["Datentyp"]):
                errors.append(f"{label}: Burklimat-Datentyp fehlt")

            if self._text(row["Typ"]).upper() in self.ANALOG_TYPES:
                for column in ("Einheit", "Signal-art", "Komma-position"):
                    if self._is_empty(row[column]):
                        errors.append(f"{label}: {column} fehlt für {row['Typ']}")

            for column in ("Werk", "SPS-Nr.", "Geb.Nr."):
                if not self._is_integer_value(row[column]):
                    errors.append(
                        f"{label}: {column} muss eine ganze Zahl sein "
                        f"(Wert: {self._text(row[column])!r})"
                    )

        self._validate_duplicate_datapoints(
            active_rows, errors, source_excel_rows
        )
        self._validate_duplicate_io_channels(
            active_rows, errors, source_excel_rows
        )

        if errors:
            raise DataValidationError(errors)
        return True

    def _validate_duplicate_datapoints(
        self, active_rows, errors, source_excel_rows=None
    ):
        occurrences = {}
        for index, row in active_rows:
            datapoint = self._text(row["Datenpunkte(14)"])
            occurrences.setdefault(datapoint, []).append((index, row))

        for datapoint, rows in occurrences.items():
            if len(rows) < 2:
                continue
            source_rows = (source_excel_rows or {}).get(datapoint, [])
            if source_rows:
                row_numbers = ", ".join(str(number) for number in source_rows)
                location = f"Excel-Zeilen {row_numbers}"
            else:
                location = "automatisch erzeugten Zeilen"
            errors.append(
                f"Datenpunkt {datapoint} ist mehrfach vorhanden ({location})"
            )

    def _validate_duplicate_io_channels(
        self, active_rows, errors, source_excel_rows=None
    ):
        occurrences = {}
        for index, row in active_rows:
            if not self._has_hardware(row) or self._is_empty(row["IO-Nr"]):
                continue
            key = tuple(
                self._text(row[column])
                for column in ("Rack", "Modul-Nr.", "IO-Nr")
            )
            occurrences.setdefault(key, []).append((index, row))

        for (rack, module, io_number), rows in occurrences.items():
            if len(rows) < 2:
                continue
            datapoints = []
            for index, row in rows:
                datapoint = self._text(row["Datenpunkte(14)"])
                label = self._row_label(index, row, source_excel_rows)
                datapoints.append(f"{datapoint}: {label.split(' (', 1)[0]}")
            errors.append(
                f"Rack {rack}, Modul {module}, IO {io_number} ist mehrfach "
                f"belegt ({', '.join(datapoints)})"
            )
