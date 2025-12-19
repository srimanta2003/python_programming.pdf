from dataclasses import dataclass, asdict


@dataclass
class Student:
    roll: str
    name: str
    department: str
    marks: float

    def to_dict(self):
        d = asdict(self)
        # Ensure marks stored as string for CSV
        d["marks"] = str(d["marks"])
        return d

    @classmethod
    def from_dict(cls, d):
        marks_raw = d.get("marks", "")
        try:
            marks = float(marks_raw) if marks_raw != "" else 0.0
        except (TypeError, ValueError):
            marks = 0.0
        return cls(
            roll=d.get("roll", "").strip(),
            name=d.get("name", "").strip(),
            department=d.get("department", "").strip(),
            marks=marks,
        )
