from functions.write_file import write_file

def show(label: str, working_directory: str, file_path: str, content: str) -> None:
    result = write_file(working_directory, file_path, content)
    indent = "    " if result.startswith("Error:") else "  "
    print(f"Result for {label}:")
    for line in result.split("\n"):
        print(f"{indent}{line}")

show("lorem.txt", "calculator", "lorem.txt", "wait, this isn't lorem ipsum")

show("morelorem.txt", "calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")

show("/tmp/temp.txt", "calculator", "/tmp/temp.txt", "this should not be allowed")