
import subprocess
import os
import sys

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": (
            "Execute an existing Python file within the working "
            "directory and return its output. This function does "
            "not create or modify files."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the Python file to execute, "
                        "relative to the working directory"
                    ),
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": (
                        "Optional command-line arguments "
                        "passed to the Python file"
                    ),
                },
            },
            "required": ["file_path"],
            "additionalProperties": False,
        },
    },
}


def run_python_file(
    working_directory: str,
    file_path: str,
    args: list[str] | None = None
) -> str:

    try:
        absolute_working_directory = os.path.realpath(
            working_directory
        )

        absolute_file_path = os.path.realpath(
            os.path.join(
                absolute_working_directory,
                file_path
            )
        )

        valid_target_dir = (
            os.path.commonpath([
                absolute_working_directory,
                absolute_file_path
            ]) == absolute_working_directory
        )

        if not valid_target_dir:
            raise ValueError(
                f'Error: Cannot execute "{file_path}" '
                'as it is outside the permitted working directory'
            )

        if not os.path.isfile(absolute_file_path):
            raise ValueError(
                f'Error: "{file_path}" does not exist '
                'or is not a regular file'
            )

        if os.path.splitext(absolute_file_path)[1] != ".py":
            raise ValueError(
                f'Error: "{file_path}" is not a Python file'
            )

        command = [sys.executable, absolute_file_path]

        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=absolute_working_directory,
            capture_output=True,
            text=True,
            timeout=30
        )

        output = []

        if result.stdout:
            output.append(f"STDOUT: {result.stdout.strip()}")

        if result.stderr:
            output.append(f"STDERR: {result.stderr.strip()}")

        if result.returncode != 0:
            output.append(
                f"Process exited with code {result.returncode}"
            )

        if not output:
            return "No output produced"

        return "\n".join(output)

    except ValueError as e:
        return str(e)

    except subprocess.TimeoutExpired:
        return "Error: Command timed out"

    except Exception as e:
        return f"Error: executing Python file: {e}"
