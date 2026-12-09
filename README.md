# Student Performance Analysis — Python Project

A Python command-line application that reads student marks from a CSV file, validates the data, calculates averages and grades, identifies the top performer, and exports a summary report.

## Skills demonstrated

- Python functions, modules, dictionaries, lists, and file handling
- Reading and writing CSV files with the built-in `csv` module
- Input validation and exception handling
- Data processing with `statistics`
- Sorting and aggregation
- Unit testing with `unittest`

## Project structure

```text
student_performance_analysis_python/
├── main.py
├── data/
│   └── students.csv
├── tests/
│   └── test_main.py
└── README.md
```

## Run the project

Requires Python 3.9 or later. No third-party packages are required.

```bash
python main.py
```

To use another CSV file:

```bash
python main.py path/to/your_students.csv
```

The input CSV must contain these columns: `student_id`, `name`, `python`, `sql`, and `mathematics`. Marks must be between 0 and 100.

The generated report is saved to `output/performance_report.csv`.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## How it works

1. Reads student records from a CSV file.
2. Validates the required columns and mark ranges.
3. Calculates each student's average and assigns a grade.
4. Calculates subject-wise and overall class averages.
5. Identifies the highest-performing student.
6. Prints the report and exports the results to CSV.

## Note

This is a demonstration project using sample data. Review and run the code before describing it in an interview.
