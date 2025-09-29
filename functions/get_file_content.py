import os

def get_file_content(working_directory, file_path):
    root = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, file_path))

    if os.path.commonpath([root, target]) != root:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target):
        f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        MAX_CHARS = 10000

        with open(file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            
        return content
    except Exception as e:
        return f"Error: {e}"