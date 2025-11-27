import os
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    abs_working = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working, file_path)
    abs_path = os.path.abspath(full_path)
    base_prefix = abs_working + os.sep

    if not abs_path.startswith(base_prefix) and abs_path != abs_working:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(abs_path):
        return f'Error: File "{file_path}" not found.'
    elif not abs_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    else:
        try: 
            result = subprocess.run(
                ["python", abs_path] + args,
                cwd=abs_working,
                capture_output=True,
                text=True,
                timeout=30,
                check=False
            )
            ## Outputs from the result variable
            stdout = result.stdout
            stderr = result.stderr

            if not stdout and not stderr:
                return "No output produced."
            output = f"STDOUT:{stdout}\nSTDERR:{stderr}"
            if result.returncode != 0:
                return "Process exited with code {}".format(result.returncode)
            return output
        except Exception as e:
            return f"Error: executing Python file: {e}"


