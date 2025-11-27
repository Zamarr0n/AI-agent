import os 


def get_file_content(working_directory, file_path):
    abs_working = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working, file_path)
    abs_path = os.path.abspath(full_path)
    max_chars = 10000
    base_prefix = abs_working + os.sep

    if not abs_path.startswith(base_prefix) and abs_path != abs_working:
         return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(abs_path):
         return f'Error: File not found or is not a regular file: "{file_path}"'
    else:
        try:
            with open(abs_path, "r", encoding="utf-8") as file:
                content = file.read(max_chars)
                if len(content) > max_chars:
                    return f'"{file_path}" truncated at 10000 characters\n{content}'
                return content
        except Exception as e:
            return f"Error: {e}"

         
