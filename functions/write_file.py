import os

def write_file(working_directory, file_path, content):
    ## This 3 variables are used in multiple functions, all they are doing
    ## is to check if the file is inside the working directory
    abs_working = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working, file_path)
    abs_path = os.path.abspath(full_path)
    base_prefix = abs_working + os.sep

    if not abs_path.startswith(base_prefix) and abs_path != abs_working:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        os.makedirs(os.path.dirname(abs_path), exist_ok=True)
        with open(abs_path, "w", encoding="utf-8") as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"
