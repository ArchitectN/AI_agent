import os

def get_files_info(working_directory, directory="."):
    root = os.path.abspath(working_directory)
    target = os.path.abspath(os.path.join(working_directory, directory))


    if os.path.commonpath([root, target]) != root:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'


    if not os.path.isdir(target):
        return f'Error: "{directory}" is not a directory'


    try:
        items = os.listdir(target)
        lines = []
        for name in items:
            full = os.path.join(target, name)
            file_size = os.path.getsize(full)
            is_dir = os.path.isdir(full)
            lines.append(f'- {name}: file_size={file_size} bytes, is_dir={is_dir}')
        return "\n".join(lines)
    except Exception as e:
        return f"Error: {e}"
