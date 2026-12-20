def student_info(name: str, course: str, marks: int) -> str:
    return f"Name: {name} | Course: {course} | Marks: {marks}"


result = student_info(course="BCA", marks=88, name="Riya")
print(result)
