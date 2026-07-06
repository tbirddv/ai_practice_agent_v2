from functions.write_file import write_file

hardcoded_working_directory = "calculator"
tests = [
    ("lorem.txt", "wait, this isn't lorem ipsum"),
    ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    ("/tmp/temp.txt", "this should not be allowed"),
    ("pkg/newdir/newfile.txt", "this should be allowed and create the new directory"),
]

for file_path, content in tests:
    print(f"Result for writing to '{file_path}':")
    print(write_file(hardcoded_working_directory, file_path, content))