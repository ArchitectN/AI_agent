import os

def get_files_info(working_directory, directory="."):
    print(working_directory)
    directory = os.path.abspath(directory)
    print(directory)
    
    full_path = os.path.join(working_directory, directory)
    print(full_path)

    #if os.path.abspath(directory) != working_directory:
    #    f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    #elif directory