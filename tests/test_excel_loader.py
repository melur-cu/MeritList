import tempfile
from pathlib import Path

from openpyxl import Workbook

from meritlist.excel_loader import load_excel_students


def test_load_excel_students_from_file():
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(["student_id", "name", "score"])
    sheet.append(["S001", "Alice", 92.5])
    sheet.append(["S002", "Bob", 87.0])

    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "students.xlsx"
        workbook.save(path)

        students = load_excel_students(path)

        assert len(students) == 2
        assert students[0].student_id == "S001"
        assert students[0].score == 92.5
