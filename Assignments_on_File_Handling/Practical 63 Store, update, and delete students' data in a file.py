FILE_NAME = "students.txt"


def add_student(roll: str, name: str, marks: float) -> None:
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(f"{roll},{name},{marks}\n")


def view_students() -> None:
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            print(f.read().strip() or "No records found.")
    except FileNotFoundError:
        print("No records found.")


def update_student(roll: str, new_marks: float) -> None:
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 3 and parts[0] == roll:
                    f.write(f"{parts[0]},{parts[1]},{new_marks}\n")
                else:
                    f.write(line)
    except FileNotFoundError:
        print("File not found.")


def delete_student(roll: str) -> None:
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            lines = f.readlines()
        with open(FILE_NAME, "w", encoding="utf-8") as f:
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) == 3 and parts[0] == roll:
                    continue
                f.write(line)
    except FileNotFoundError:
        print("File not found.")


add_student("101", "Ananya", 85)
add_student("102", "Rohan", 78)
update_student("102", 82)
delete_student("101")
view_students()
