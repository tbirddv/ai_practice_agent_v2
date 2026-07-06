from functions.run_python_file import run_python_file

hardcoded_working_directory = "calculator"
tests = [
    ("main.py", None),
    ("main.py", ["3 + 5"]),
    ("tests.py", None),
    ("../main.py", None),
    ("nonexistent.py", None),
    ("lorem.txt", None),
    ]

for test_file, test_args in tests:
    print(f"Result for running '{test_file}' with args {test_args}:")
    print(run_python_file(hardcoded_working_directory, test_file, test_args))