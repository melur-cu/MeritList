from typing import Iterable

from .database import save_students, get_merit_list
from .models import Student


def build_merit_list(students: Iterable[Student]) -> list[Student]:
    ordered = sorted(students, key=lambda student: (-student.score, student.name))
    for index, student in enumerate(ordered, start=1):
        student.rank = index
    return ordered


def persist_merit_list(students: Iterable[Student]) -> None:
    save_students(students)


def load_saved_merit(limit: int | None = None) -> list[Student]:
    return get_merit_list(limit)
