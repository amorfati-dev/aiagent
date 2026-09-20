import os
from os.path import commonpath


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path_wdir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(absolute_path_wdir, directory))

        valid_target_dir = (
            os.path.commonpath([absolute_path_wdir, target_dir]) == absolute_path_wdir
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"
