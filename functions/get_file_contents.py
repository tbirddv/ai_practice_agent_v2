from functions.utils import *
from config import max_characters

def get_file_contents(working_directory: str, file_path: str) -> str:
    absolute_working_dir, target_file_path = get_file_path(working_directory, file_path)
    error_message = check_valid_target(absolute_working_dir, target_file_path, file_path, type=CheckValidTargetType.FILE)
    if error_message:
        return error_message
    with open(target_file_path, 'r') as file:
        contents = file.read(max_characters)  # Read up to max_characters
        if file.read(1):  # Check if there's more content beyond the first max_characters
            contents += f"[...file \"{file_path}\" truncated at {max_characters} characters]"
    return contents

schema_get_file_contents = {
    "type": "function",
    "function": {
        "name": "get_file_contents",
        "description": "Reads the contents of a specified file relative to the working directory, up to a maximum number of characters defined in the configuration",
        "parameters": {
            "required": ["file_path"],
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory",
                },
            },
        },
    },
}