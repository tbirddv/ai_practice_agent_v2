import os
from enum import Enum
from turtle import st

class CheckValidTargetType(Enum):
    FILE = "file"
    DIRECTORY = "directory"
    WRITE = "write"
    EXECUTE = "execute"

def get_file_path(working_directory: str, target_path: str) -> tuple[str, str]:
    absolute_working_dir = os.path.abspath(working_directory)
    target_file_path = os.path.normpath(os.path.join(absolute_working_dir, target_path))
    return absolute_working_dir, target_file_path

def check_valid_target(working_directory: str, path: str, relative_path: str | None = None, type: CheckValidTargetType=CheckValidTargetType.DIRECTORY) -> str | None:
    if not relative_path:
        relative_path = path
    match type:
        case CheckValidTargetType.FILE:
            if not os.path.isfile(path):
                return f"Error: File not found or is not a regular file: \"{relative_path}\""
        case CheckValidTargetType.WRITE:
            if os.path.isdir(path):
                return f"Error: Cannot write to \"{relative_path}\" as it is a directory"
            os.makedirs(os.path.dirname(path), exist_ok=True)  # Ensure the directory exists for writing
        case CheckValidTargetType.DIRECTORY:
            if not os.path.isdir(path):
                return f"Error: \"{relative_path}\" is not a directory"
        case CheckValidTargetType.EXECUTE:
            if not os.path.isfile(path):
                return f'Error: "{relative_path}" does not exist or is not a regular file'
            if not relative_path.endswith(".py"):
                return f'Error: "{relative_path}" is not a Python file'
    if not os.path.commonpath([working_directory, path]) == working_directory:
        match type:
            case CheckValidTargetType.FILE:
                return f"Error: Cannot read \"{relative_path}\" as it is outside the permitted working directory"
            case CheckValidTargetType.WRITE:
                return f"Error: Cannot write to \"{relative_path}\" as it is outside the permitted working directory"
            case CheckValidTargetType.DIRECTORY:
                return f"Error: Cannot list \"{relative_path}\" as it is outside the permitted working directory"
            case CheckValidTargetType.EXECUTE:
                return f"Error: Cannot execute \"{relative_path}\" as it is outside the permitted working directory"