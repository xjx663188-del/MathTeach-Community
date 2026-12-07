from pathlib import Path
import unittest
from verify_demo import check_source, check_editions

source = (Path(__file__).resolve().parent / "examples/exercises.tex").read_text(encoding="utf-8")

class DemoTest(unittest.TestCase):
    def test_good_answers(self):
        self.assertEqual(check_source(source), [160, 78])

    def test_bad_answer_rejected(self):
        wrong = source.replace(r"\boxed{160}", r"\boxed{80}", 1)
        self.assertNotEqual(wrong, source)
        with self.assertRaisesRegex(ValueError, "Answer mismatch"):
            check_source(wrong)

    def test_printed_keys_cannot_be_swapped(self):
        student = "学生版\n1. 展开式中\n2. 求前六项和\n"
        teacher = "教师版\n1. 展开式中\n答案\n78\n选出三个因子\n2. 求前六项和\n答案\n160\n从第2项到第5项相隔三步"
        with self.assertRaisesRegex(ValueError, "question 1"):
            check_editions(student, teacher, [160, 78])

    def test_student_cannot_print_teacher_label(self):
        student = "学生版\n1. 展开式中\n解析\n2. 求前六项和\n"
        teacher = "教师版\n1. 展开式中\n答案\n160\n选出三个因子\n2. 求前六项和\n答案\n78\n从第2项到第5项相隔三步"
        with self.assertRaisesRegex(ValueError, "label leaked"):
            check_editions(student, teacher, [160, 78])

if __name__ == "__main__":
    unittest.main()
