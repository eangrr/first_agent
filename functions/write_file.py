
import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": (
            "Creates or overwrites a file within the permitted "
            "working directory. The content must contain the "
            "complete contents of the file."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the file relative to "
                        "the working directory"
                    ),
                },
                "content": {
                    "type": "string",
                    "description": "Complete content to write to the file",
                },
            },
            "required": ["file_path", "content"],
            "additionalProperties": False,
        },
    },
}


def write_file(
    working_directory: str,
    file_path: str,
    content: str
) -> str:

    try:
        working_dir_abs = os.path.realpath(working_directory)

        file = os.path.realpath(
            os.path.join(working_dir_abs, file_path)
        )

        valid_target_dir = (
            os.path.commonpath([working_dir_abs, file])
            == working_dir_abs
        )

        if not valid_target_dir:
            raise ValueError(
                f'Cannot write to "{file_path}" as it is '
                'outside the permitted working directory'
            )

        if os.path.isdir(file):
            raise ValueError(
                f'Cannot write to "{file_path}" as it is a directory'
            )

        os.makedirs(os.path.dirname(file), exist_ok=True)

        with open(file, "w", encoding="utf-8") as f:
            f.write(content)

    except (ValueError, OSError) as e:
        return f"Error: {e}"

    return (
        f'Successfully wrote to "{file_path}" '
        f'({len(content)} characters written)'
    )
