"""Independent answers for the two fixed original examples, plus a PDF smoke check."""
from pathlib import Path
import re
import pymupdf
import sys

root = Path(__file__).resolve().parent

def answers():
    coefficients = [1]
    for _ in range(6):
        next_row = [0] * (len(coefficients) + 1)
        for i, value in enumerate(coefficients):
            next_row[i] += value
            next_row[i + 1] += 2 * value
        coefficients = next_row
    d, remainder = divmod(19 - 7, 5 - 2)
    assert remainder == 0
    return [coefficients[3], sum(7 + (n - 2) * d for n in range(1, 7))]

def pdf_text(path):
    with pymupdf.open(path) as document:
        if len(document) != 1:
            raise ValueError(f"Unexpected page count in {path.name}: {len(document)}")
        return document[0].get_text()

def check_source(data):
    keys = list(map(int, re.findall(r'\\Solution\{\$\\boxed\{([0-9]+)\}', data)))
    wanted = answers()
    if keys != wanted:
        raise ValueError(f"Answer mismatch: found {keys}; independently computed {wanted}")
    return wanted

def question_blocks(page):
    parts = re.split(r"(?m)^\s*([1-9][0-9]*)\.\s+", page)
    ids = [int(number) for number in parts[1::2]]
    if ids != [1, 2]:
        raise ValueError(f"Unexpected example numbering: {ids}")
    return dict(zip(ids, parts[2::2]))

def check_editions(student, teacher, wanted):
    compact = lambda s: re.sub(r"\s+", "", s)
    stems = ("展开式中", "求前六项和")
    if "学生版" not in student or "教师版" not in teacher:
        raise ValueError("Edition label mismatch")
    students, teachers = question_blocks(student), question_blocks(teacher)
    for num, (key, stem) in enumerate(zip(wanted, stems), start=1):
        if stem not in compact(students[num]) or stem not in compact(teachers[num]):
            raise ValueError(f"Missing question text in question {num}")
        printed = re.findall(r"(?m)^\s*答案[ \t]*\r?\n\s*(\d+)[ \t]*$", teachers[num])
        if printed != [str(key)]:
            raise ValueError(f"Printed teacher key mismatch in question {num}: {printed}")
        if re.search(rf"(?<!\d){key}(?!\d)", student):
            raise ValueError(f"Answer {key} leaked into student PDF")
    for label in ("答案", "解析", "核心方法", "易错点"):
        if label in compact(student):
            raise ValueError(f"Teacher-only label leaked: {label}")
    for teacher_only in ("选出三个因子", "从第2项到第5项相隔三步"):
        if teacher_only not in compact(teacher) or teacher_only in compact(student):
            raise ValueError("Teacher-only content check failed")

def verify(folder):
    wanted = check_source((root / "examples/exercises.tex").read_text(encoding="utf-8"))
    check_editions(*(pdf_text(folder / f"{variant}.pdf") for variant in ("student", "teacher")), wanted)
    print(f"PASS: example answers {wanted}; both question sets and teacher-only text checked")

if __name__ == "__main__":
    try:
        verify(Path(sys.argv[1]))
    except (IndexError, OSError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
