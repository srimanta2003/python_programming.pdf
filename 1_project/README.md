# Smart Academic Assistant

An advanced, extensible Python project for college students. It provides:

- GPA calculator with support for letter or numeric grades and credit-weighted averages.
- Simple schedule planner (stores events locally in JSON).
- Spaced-repetition flashcards (SM-2 algorithm) for study sessions.
- A small CLI wrapper to interact with the tools.

This project is meant as a foundation you can extend with OCR/PDF parsing, web scraping for research, integrations with calendars, or ML-based summarization.

How to install

Create a virtual environment and install requirements:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run tests:

```bash
pytest -q
```

Quick examples (Python API):

```py
from smart_academic_assistant.gpa import calculate_gpa

courses = [
    {"grade": "A", "credits": 3},
    {"grade": "B+", "credits": 4},
]
print(calculate_gpa(courses))
```

Or use the CLI:

```bash
python -m smart_academic_assistant.cli gpa --courses '[{"grade":"A","credits":3},{"grade":"B+","credits":4}]'
```

License: MIT
