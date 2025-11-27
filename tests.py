# python
## from functions.get_files_info import get_files_info

## from functions.get_file_content import get_file_content

## from functions.write_file import write_file

from functions.run_python_file import run_python_file

def main():
    """ print("Result for current directory:")
    print(" " + get_files_info("calculator", "."))

    print("\nResult for 'pkg' directory:")
    print(" " + get_files_info("calculator", "pkg"))

    print("\nResult for '/bin' directory:")
    print(" " + get_files_info("calculator", "/bin"))

    print("\nResult for '../' directory:")
    print(" " + get_files_info("calculator", "../"))
 """
    """ print("Result for Calculator:")
    print(get_file_content("calculator", "lorem.txt"))
    print("\nResult for main.py:")
    print(get_file_content("calculator", "main.py"))
    print("\nResult for pkg/calculator.py:")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("\nResult for /bin/cat:")
    print(get_file_content("calculator", "/bin/cat"))  ##(this should return an error string)
    print("\nResult for pkg/does_not_exist.py:")
    print(get_file_content("calculator", "pkg/does_not_exist.py")) ## (this should return an error string)
 """
    """ print("Writing files tests:")
    print(" Result for lorem.txt:")
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(" Result for pkg/morelorem.txt:")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(" Result for /tmp/temp.txt:")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
     """
    print("Running Python file tests:")
    print(" Result for main.py without args:")
    print( run_python_file("calculator", "main.py") )
    print(" Result for main.py with args '3 + 5':")
    print( run_python_file("calculator", "main.py", ["3 + 5"]) )
    print(" Result from test.py")
    print(run_python_file("calculator", "tests.py") )
    print(" Result from main")
    print(run_python_file("calculator", "../main.py") )
    print(" Result from non-python file:")
    print( run_python_file("calculator", "nonexistent.py") )
    print(" Result from file outside working directory:")
    print( run_python_file("calculator", "lorem.txt") )

if __name__ == "__main__":
    main()