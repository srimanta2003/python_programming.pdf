"""GPA calculation utilities."""
from typing import List, Dict

LETTER_TO_POINT = {
    "A+": 4.0,
    "A": 4.0,
    "A-": 3.7,
    "B+": 3.3,
    "B": 3.0,
    "B-": 2.7,
    "C+": 2.3,
    "C": 2.0,
    "C-": 1.7,
    "D+": 1.3,
    "D": 1.0,
    "F": 0.0,
}


def _to_points(grade: str) -> float:
    """Convert a grade (letter or numeric string) to numeric points.

    Accepts letter grades in LETTER_TO_POINT keys or numeric strings like '3.5'.
    """
    if isinstance(grade, (int, float)):
        return float(grade)
    g = grade.strip().upper()
    if g in LETTER_TO_POINT:
        return LETTER_TO_POINT[g]
    try:
        return float(g)
    except ValueError:
        raise ValueError(f"Unknown grade format: {grade}")


def calculate_gpa(courses: List[Dict]) -> float:
    """Calculate credit-weighted GPA.

    courses: list of dicts with keys: 'grade' (str or number) and 'credits' (number)

    Returns GPA rounded to 3 decimals.
    """
    total_points = 0.0
    total_credits = 0.0
    for c in courses:
        pts = _to_points(c["grade"])
        cred = float(c.get("credits", 0))
        total_points += pts * cred
        total_credits += cred
    if total_credits == 0:
        return 0.0
    return round(total_points / total_credits, 3)
