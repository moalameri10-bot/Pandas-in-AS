import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "Code"))

from DataValidator import DataValidationError
from main import write_error_log


class ErrorLoggingTest(unittest.TestCase):
    def test_validation_error_is_written_without_traceback(self):
        error = DataValidationError([
            "Excel-Zeile 12 (AAA0001Gxxx001): Burklimat-Datentyp fehlt",
            "Excel-Zeile 18 (AAA0001Gxxx002): Signal-art fehlt für AI",
        ])

        with tempfile.TemporaryDirectory() as temp_dir:
            path = write_error_log(error, temp_dir, "2026.08.18_12-00")
            content = Path(path).read_text(encoding="utf-8")

        self.assertIn("Validierungsfehler in Var_Eplan.xlsx", content)
        self.assertIn("Excel-Zeile 12", content)
        self.assertIn("Excel-Zeile 18", content)
        self.assertNotIn("Traceback", content)

    def test_technical_error_keeps_traceback(self):
        try:
            raise RuntimeError("Technischer Testfehler")
        except RuntimeError as error:
            with tempfile.TemporaryDirectory() as temp_dir:
                path = write_error_log(error, temp_dir, "2026.08.18_12-01")
                content = Path(path).read_text(encoding="utf-8")

        self.assertIn("Traceback", content)
        self.assertIn("RuntimeError: Technischer Testfehler", content)


if __name__ == "__main__":
    unittest.main()
