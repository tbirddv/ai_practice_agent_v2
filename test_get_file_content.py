from functions.get_file_contents import get_file_contents

result = get_file_contents("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

hardcoded_working_directory = "calculator"
tests = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]

for test in tests:
    print(f"Result for '{test}':")
    print(get_file_contents(hardcoded_working_directory, test))

