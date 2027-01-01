from functions.get_files_info import get_files_info


def show(label: str, working_directory: str, directory: str) -> None:
    result = get_files_info(working_directory, directory)
    indent = "    " if result.startswith("Error:") else "  "
    print(f"Result for {label}:")
    for line in result.split("\n"):
        print(f"{indent}{line}")


show("current directory", "calculator", ".")
show("'pkg' directory", "calculator", "pkg")
show("'/bin' directory", "calculator", "/bin")
show("'../' directory", "calculator", "../")