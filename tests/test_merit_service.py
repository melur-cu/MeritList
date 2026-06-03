import pytest

from meritlist.models import Student
from meritlist.merit_service import build_merit_list


def test_build_merit_list_assigns_rank():
    students = [
        Student(student_id="1", name="Alice", score=95.0),
        Student(student_id="2", name="Bob", score=88.5),
    ]

    merit_list = build_merit_list(students)

    assert merit_list[0].rank == 1
    assert merit_list[1].rank == 2
    assert merit_list[0].name == "Alice"
