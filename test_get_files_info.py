from functions.get_files_info import get_files_info

hardcoded_working_directory = "calculator"
tests = [".", "pkg", "/bin", "../", "main.py"]

for test in tests: 
    if test == ".":
        print(f"Result for current directory:")
    else:
        print(f"Result for '{test}' directory:")
    print(get_files_info(hardcoded_working_directory, test))