def check_syntax(file_path):
    try:
        # Read the content of the given Python file
        with open(file_path, "r") as file:
            code = file.read()

        # Try compiling the code to check for syntax errors
        compile(code, file_path, "exec")
        print(f"✅ No syntax errors found in '{file_path}'.")

    except SyntaxError as e:
        # Catch syntax errors and display details
        print(f"❌ Syntax Error in file '{file_path}'")
        print(f"   Line {e.lineno}: {e.text.strip() if e.text else ''}")
        print(f"   {e.msg}")

    except Exception as e:
        # Catch any other exceptions (like file not found)
        print(f"⚠ Error: {e}")


if __name__ == "_main_":
    # Ask user for file path input
    file_path = input("Enter the path of the Python file to check: ").strip()
    check_syntax(file_path)