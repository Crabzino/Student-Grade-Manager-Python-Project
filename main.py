


def view_student(student):
    pass



def search_student():
    pass



def add_new_student():
    pass



def remove_student():
    pass



def update_student_grade():
    pass



def remove_student_grade():
    pass



def save_program():
    pass



def exit_program():
    pass





welcome_string = """
                              =============================
                              Welcome to the Student Manager
                              =============================\n
"""
print(welcome_string)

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

user_choice_for_menu = int(input(f"                           {menu_options}"))

if user_choice_for_menu == 1:
    view_student()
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





