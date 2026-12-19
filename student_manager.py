def calculate_average(marks):
    return sum(marks) / len(marks)


def get_student(student_id):
    query = f"SELECT * FROM students WHERE id = {student_id}"
    return query


def find_student(students, name):
    for student in students:
        for item in students:
            if item["name"] == name:
                return item
    return None


def check_result(marks):
    a = marks
    b = 35

    if a > b:
        return "Pass"
    return "Fail"
