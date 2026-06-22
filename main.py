from student import Student
from file_manager import save_students, load_students

students = load_students()


def view_students():
    if not students:
        print("No Students found")
    else:
        for student in students:
            student.display_info()
            print("-" * 30)



def search_student():
    user_student_find = input("Which student would you like to search for? ")
    for student in students:
        if student.student_name == user_student_find.title():
            student_needed = student.display_info()
            return student_needed
    print(f"{user_student_find.title()} not found. Please make sure the student has been added and saved successfully.")


def add_new_student():
    user_answer1 = input("Adding a new student requires the following: Full name, Grades, Courses and Age. Do you have these? ")
    if user_answer1.lower().strip() == "yes":
        user_input_name = input("Provide the student's full name: ").title()
        user_input_grades1 = int(input("How many grades would you like to add? "))
        new_grade_list = []
        for num in range(user_input_grades1):
            user_input_grades2 = int(input(f"Provide grade {num + 1}: "))
            new_grade_list.append(user_input_grades2)  
        new_course_list = []
        for i in range(len(new_grade_list)):
            user_input_courses = input(f"Provide course {i + 1}: ").title() 
            new_course_list.append(user_input_courses)
        user_input_age = int(input("Provide the student's age: "))
        students.append(Student(user_input_name, new_grade_list, new_course_list, user_input_age)) 
        print(f"{user_input_name} has been added successfully.")



def remove_student():
    user_input_remove = input("Which student would you like to remove? ")
    for student in students:
        if student.student_name == user_input_remove.title():
            students.remove(student)
            print(f"{user_input_remove.title()} removed successfully.")
            return
    print("Student not found")



def update_student_grade():
    grade_change_student = input("Which student would you like to change the grade for? ")
    grade_for_course = input("Which course would you like to change the grade for? ")
    new_grade_for_student = int(input("Provide the new grade: "))
    for student in students:
        if student.student_name == grade_change_student.title():
            student.update_grade(grade_for_course, new_grade_for_student)
            print("Grade updated successfully.")
            return
    print("Student not found.")
            




def remove_student_grade():
    grade_remove_student = input("Which student would you like to remove the grade for? ")
    grade_remove_for_course = input("To remove a grade, we need to remove the course associated with it. Which course is this for? ")
    for student in students:
        if student.student_name == grade_remove_student.title():
            student.remove_grade(grade_remove_for_course)
            print("Course and grade removed successfully.")
            return
    print("Student not found.")





def save_program():
    save_students(students)



def exit_program():
    print("Goodbye")
    exit()





welcome_string = """
                              =============================
                              Welcome to the Student Manager
                              =============================\n
"""

menu_options = """Choose one of the following options:\n
                               1. View students
                               2. Search student
                               3. Add new student
                               4. Remove A student
                               5. Update student grade
                               6. remove student grade
                               7. Save
                               8. Exit
"""

if __name__ == "__main__":
    print(welcome_string)
    while True:
        user_choice_for_menu = int(input(f"                           {menu_options}"))
        if user_choice_for_menu == 1:
            view_student_option = int(input("Choose an option:   1. View all students   2. View a student"))
            if view_student_option == 1:
                view_students()
        elif user_choice_for_menu == 2:
            search_student()
        elif user_choice_for_menu == 3:
            add_new_student()
        elif user_choice_for_menu == 4:
            remove_student()
        elif user_choice_for_menu == 5:
            update_student_grade()
        elif user_choice_for_menu == 6:
            remove_student_grade()
        elif user_choice_for_menu == 7:
            save_program()
        elif user_choice_for_menu == 8:
            exit_program()


    






