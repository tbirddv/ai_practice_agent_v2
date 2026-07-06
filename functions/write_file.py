from functions.utils import *

def write_file(working_directory: str, file_path: str, content: str) -> str:
    absolute_working_dir, target_file_path = get_file_path(working_directory, file_path)
    error_message = check_valid_target(absolute_working_dir, target_file_path, file_path, type=CheckValidTargetType.WRITE)
    if error_message:
        return error_message
    
    with open(target_file_path, 'w') as file:
        file.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes content to a specified file relative to the working directory, creating directories as needed, and returns a success message or error messages",
        "parameters": {
            "type": "object",
            "required": ["file_path", "content"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to write to, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file",
                },
            },
        },
    },
}