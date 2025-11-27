import os 


def get_files_info(working_directory, directory = "."):
    abs_working = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working, directory)
    abs_path = os.path.abspath(full_path)

    base_prefix = abs_working + os.sep
    

    if not abs_path.startswith(base_prefix) and abs_path != abs_working:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'  
    elif not os.path.isdir(abs_path):
        return f'Error: "{directory}" is not a directory'
    else:
        all_items = os.listdir(abs_path)
        all_fileslist = []
        try:
            for file in all_items:
                full = os.path.join(abs_path, file)
                size = os.path.getsize(full)
                is_dir = os.path.isdir(full)
                all_fileslist.append(f"- {file}: file_size={size} bytes, is_dir={is_dir}")
            return "\n".join(all_fileslist) 
        except Exception as e:
            return f"Error: {e}" 
        




""" 
ejemplo a retornar:
- README.md: file_size=1032 bytes, is_dir=False
- src: file_size=128 bytes, is_dir=True
- package.json: file_size=1234 bytes, is_dir=False 
"""