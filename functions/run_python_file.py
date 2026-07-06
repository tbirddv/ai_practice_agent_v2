from functions.utils import *
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    absolute_working_dir, target_file_path = get_file_path(working_directory, file_path)
    error_message = check_valid_target(absolute_working_dir, target_file_path, file_path, type=CheckValidTargetType.EXECUTE)
    if error_message:
        return error_message
    command = ["python", target_file_path]
    if args:
        command.extend(args)

    try:
        result = subprocess.run(
            command,
            cwd=absolute_working_dir,
            capture_output=True,
            text=True,
            timeout=30,  # Set a timeout for the command
        )
    except Exception as e:
        return f"Error: Command execution failed. {str(e)}"
    if result.returncode != 0:
        return f"Error: Command failed. Process exited with code {result.returncode}\n{result.stderr}"
    if not result.stdout and not result.stderr:
        return "Error: Process completed but no output produced."
    return f"STDOUT:{result.stdout}\nSTDERR:{result.stderr}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes a specified Python file relative to the working directory, with optional command-line arguments, and returns the output or error messages",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string",},
                    "description": "Optional list of command-line arguments to pass to the Python file",
                },
            },
        },
    },
}