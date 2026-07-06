from functions.utils import *

def get_files_info(working_directory: str, directory: str = ".") -> str:
    absolute_working_dir, target_directory = get_file_path(working_directory, directory)
    error_message = check_valid_target(absolute_working_dir, target_directory, directory, type=CheckValidTargetType.DIRECTORY)
    if error_message:
        output_lines = [f"  {error_message}"]
    else:
        output_lines = [f'  Success: "{directory}" is within the working directory']
        for file in os.listdir(target_directory):
            file_path = os.path.join(target_directory, file)
            is_directory = os.path.isdir(file_path)
            size = os.path.getsize(file_path)
            output_lines.append(f"  - {file}: file_size={size} bytes, is_dir={is_directory}")
    return "\n".join(output_lines)

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}