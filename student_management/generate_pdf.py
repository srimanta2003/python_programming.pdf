from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.units import mm
from reportlab.lib import fonts
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PDF = os.path.join(os.path.dirname(PROJECT_ROOT), 'student_management.pdf')

FILES = [
    'README.md',
    'main.py',
    'student.py',
    'database.py',
    'students.csv',
    os.path.join('..', 'tests', 'test_student_management.py')
]

styles = getSampleStyleSheet()
heading = ParagraphStyle('Heading', parent=styles['Heading1'], spaceAfter=6)
code_style = ParagraphStyle('Code', fontName='Courier', fontSize=8, leading=9)
pre_style = ParagraphStyle('Pre', fontName='Courier', fontSize=8, leading=9)


def read_file(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f'Unable to read {path}: {e}'


def build_pdf():
    doc = SimpleDocTemplate(OUTPUT_PDF, pagesize=A4, rightMargin=20*mm, leftMargin=20*mm, topMargin=20*mm, bottomMargin=20*mm)
    story = []

    title = Paragraph('Student Management System - Project Files', heading)
    story.append(title)
    story.append(Spacer(1, 6))

    # Include README
    readme_path = os.path.join(os.path.dirname(PROJECT_ROOT), 'README.md')
    readme = read_file(readme_path)
    story.append(Paragraph('README.md', heading))
    story.append(Spacer(1, 2))
    story.append(Preformatted(readme, pre_style))
    story.append(Spacer(1, 8))

    # Include source files
    for fname in ['main.py', 'student.py', 'database.py', 'students.csv']:
        path = os.path.join(PROJECT_ROOT, fname)
        content = read_file(path)
        story.append(Paragraph(fname, heading))
        story.append(Spacer(1, 2))
        story.append(Preformatted(content, pre_style))
        story.append(Spacer(1, 8))

    # Include tests
    tests_path = os.path.join(os.path.dirname(PROJECT_ROOT), 'tests', 'test_student_management.py')
    tests_content = read_file(tests_path)
    story.append(Paragraph('tests/test_student_management.py', heading))
    story.append(Spacer(1, 2))
    story.append(Preformatted(tests_content, pre_style))

    doc.build(story)


if __name__ == '__main__':
    build_pdf()
    print('PDF generated at', OUTPUT_PDF)
