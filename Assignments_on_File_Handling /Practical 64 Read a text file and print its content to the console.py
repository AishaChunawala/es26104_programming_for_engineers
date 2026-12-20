def read_and_print(filename: str) -> None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
        print(content)
    except FileNotFoundError:
        print(f"Error: '{filename}' does not exist.")


path = input("Enter text file path: ")
read_and_print(path)
