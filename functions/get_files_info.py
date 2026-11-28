
import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": (
            "Lists files and subdirectories within a specified "
            "directory, including file sizes and directory status."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": (
                        "Directory relative to the working "
                        "directory. Defaults to '.'."
                    ),
                },
            },
            "required": [],
            "additionalProperties": False,
        },
    },
}


def get_files_info(
    working_directory: str,
    directory: str = "."
) -> str:

    try:
        working_dir_abs = os.path.realpath(working_directory)

        target_dir = os.path.realpath(
            os.path.join(working_dir_abs, directory)
        )

        valid_target_dir = (
            os.path.commonpath([
                working_dir_abs,
                target_dir
            ]) == working_dir_abs
        )

        if not valid_target_dir:
            raise ValueError(
                f'Cannot list "{directory}" because it is '
                'outside the working directory'
            )

        if not os.path.isdir(target_dir):
            raise ValueError(
                f'"{directory}" is not a directory'
            )

        files_info: list[str] = []

        files = sorted(os.listdir(target_dir))

        for filename in files:
            file_path = os.path.join(target_dir, filename)

            if os.path.islink(file_path):
                files_info.append(
                    f"- {filename} (symbolic link)"
                )
                continue

            is_dir = os.path.isdir(file_path)
            file_size = os.path.getsize(file_path)

            files_info.append(
                f"- {filename} file_size={file_size} bytes, "
                f"is_dir={is_dir}"
            )

        if not files_info:
            return "Directory is empty."

        return "\n".join(files_info)

    except (ValueError, OSError) as e:
        return f"Error: {e}"
