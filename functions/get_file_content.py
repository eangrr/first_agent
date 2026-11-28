
import os
from config import CHAR_LIMIT

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": (
            "Reads the contents of an existing file within "
            "the permitted working directory. Returns file "
            "contents up to the configured character limit."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": (
                        "Path to the file to read, relative "
                        "to the working directory"
                    ),
                },
            },
            "required": ["file_path"],
            "additionalProperties": False,
        },
    },
}


def get_file_content(
    working_directory: str,
    file_path: str
) -> str:

    try:
        working_directory = os.path.realpath(
            working_directory
        )

        file = os.path.realpath(
            os.path.join(working_directory, file_path)
        )

        valid_target_dir = (
            os.path.commonpath([working_directory, file])
            == working_directory
        )

        if not valid_target_dir:
            raise ValueError(
                f'Cannot read "{file_path}" as it is '
                'outside the permitted working directory'
            )

        if not os.path.isfile(file):
            raise ValueError(
                f'File not found or is not a regular file: '
                f'"{file_path}"'
            )

        with open(file, "r", encoding="utf-8") as f:
            file_content_string = f.read(CHAR_LIMIT)

            if f.read(1):
                file_content_string += (
                    f'\n[...File "{file_path}" truncated '
                    f'at {CHAR_LIMIT} characters]'
                )

        return file_content_string

    except (ValueError, OSError) as e:
        return f"Error: {e}"
