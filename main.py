"""
Student Performance Analysis
A beginner-friendly Python project that analyzes student marks from a CSV file.
Run: python main.py
Optional custom file: python main.py data/students.csv
"""
import csv
import sys
from pathlib import Path
from statistics import mean

SUBJECTS = ("python", "sql", "mathematics")


def load_students(csv_path):
    """Load student records and validate required fields and marks."""
    students = []
    with Path(csv_path).open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"student_id", "name", *SUBJECTS}
        if not required.issubset(set(reader.fieldnames or [])):
            raise ValueError(f"CSV must contain columns: {', '.join(sorted(required))}")

        for row in reader:
            marks = {subject: float(row[subject]) for subject in SUBJECTS}
            if any(mark < 0 or mark > 100 for mark in marks.values()):
                raise ValueError(f"Marks must be between 0 and 100: {row['name']}")
            students.append({
                "student_id": row["student_id"],
                "name": row["name"],
                "marks": marks,
            })
    return students


def grade_for(average):
    """Convert an average mark into a simple grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "Needs Improvement"


def build_report(students):
    """Calculate per-student and per-subject performance metrics."""
    if not students:
        return {"student_rows": [], "subject_averages": {}, "class_average": 0.0, "topper": None}

    student_rows = []
    for student in students:
        average = mean(student["marks"].values())
        student_rows.append({
            "student_id": student["student_id"],
            "name": student["name"],
            "average": average,
            "grade": grade_for(average),
        })

    subject_averages = {
        subject: mean(student["marks"][subject] for student in students)
        for subject in SUBJECTS
    }
    topper = max(student_rows, key=lambda row: row["average"])
    class_average = mean(row["average"] for row in student_rows)

    return {
        "student_rows": sorted(student_rows, key=lambda row: row["average"], reverse=True),
        "subject_averages": subject_averages,
        "class_average": class_average,
        "topper": topper,
    }


def save_report(report, output_path):
    """Save the student summary to a CSV file."""
    with Path(output_path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["student_id", "name", "average", "grade"])
        writer.writeheader()
        for row in report["student_rows"]:
            writer.writerow({
                **row,
                "average": round(row["average"], 2),
            })


def print_report(report):
    print("\nSTUDENT PERFORMANCE REPORT")
    print("-" * 72)
    print(f"{'ID':<8}{'Name':<20}{'Average':>12}{'Grade':>22}")
    print("-" * 72)
    for row in report["student_rows"]:
        print(f"{row['student_id']:<8}{row['name']:<20}{row['average']:>12.2f}{row['grade']:>22}")
    print("-" * 72)
    print(f"Class average: {report['class_average']:.2f}")
    if report["topper"]:
        print(f"Top performer: {report['topper']['name']} ({report['topper']['average']:.2f})")
    print("Subject averages:")
    for subject, average in report["subject_averages"].items():
        print(f"  {subject.title()}: {average:.2f}")


def main():
    project_dir = Path(__file__).resolve().parent
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else project_dir / "data" / "students.csv"
    output_path = project_dir / "output" / "performance_report.csv"

    try:
        students = load_students(csv_path)
        report = build_report(students)
        print_report(report)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        save_report(report, output_path)
        print(f"\nReport saved to: {output_path}")
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
