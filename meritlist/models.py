from dataclasses import dataclass, field
from typing import Any

@dataclass
class Student:
    student_id: str
    name: str
    score: float
    rank: int | None = None
    source_data: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_row(cls, row: tuple):
        student_id, name, score, rank, source_data = row
        return cls(
            student_id=student_id,
            name=name,
            score=score,
            rank=rank,
            source_data={"raw": source_data} if source_data else {},
        )
