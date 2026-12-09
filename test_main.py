import tempfile
import unittest
from pathlib import Path

from main import build_report, grade_for, load_students


class StudentPerformanceTests(unittest.TestCase):
    def test_grade_boundaries(self):
        self.assertEqual(grade_for(90), "A")
        self.assertEqual(grade_for(80), "B")
        self.assertEqual(grade_for(59), "Needs Improvement")

    def test_report_finds_topper(self):
        students = [
            {"student_id": "1", "name": "A", "marks": {"python": 90, "sql": 90, "mathematics": 90}},
            {"student_id": "2", "name": "B", "marks": {"python": 70, "sql": 70, "mathematics": 70}},
        ]
        report = build_report(students)
        self.assertEqual(report["topper"]["name"], "A")
        self.assertEqual(report["class_average"], 80)

    def test_load_sample_csv(self):
        path = Path(__file__).resolve().parents[1] / "data" / "students.csv"
        students = load_students(path)
        self.assertEqual(len(students), 5)


if __name__ == "__main__":
    unittest.main()
