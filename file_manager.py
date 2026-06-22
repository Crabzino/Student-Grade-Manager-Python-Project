from student import Student
import json


def save_students(students):
    with open("students.txt", "w") as f:
        data = [student.to_dict() for student in students]
        json.dump(data, f, indent = 4)
    print("Students saved successfully")
    





def load_students():
    try:
        with open("students.txt", "r") as f:
            data = json.load(f)
            students = []
            for entry in data:
                students.append(Student(
                    entry["Name"],
                    entry["Grades"],
                    entry["Courses"],
                    entry["Age"]
                ))
            return students
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []