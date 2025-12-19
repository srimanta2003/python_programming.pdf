from smart_academic_assistant.gpa import calculate_gpa


def test_gpa_letters_and_credits():
    courses = [{"grade": "A", "credits": 3}, {"grade": "B+", "credits": 4}]
    g = calculate_gpa(courses)
    assert abs(g - ((4.0 * 3 + 3.3 * 4) / 7)) < 0.001


def test_gpa_numeric_grades():
    courses = [{"grade": "3.5", "credits": 2}, {"grade": 4.0, "credits": 1}]
    g = calculate_gpa(courses)
    assert abs(g - ((3.5 * 2 + 4.0 * 1) / 3)) < 0.001
