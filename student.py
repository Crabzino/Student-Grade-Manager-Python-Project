class Student:
    def __init__(self, student_name, student_grades, student_courses, student_age):
        self.student_name = student_name         #full name
        self.student_grades = student_grades
        self.student_courses = student_courses
        self.student_age = student_age

    

    def update_grade(self, course, new_grade):   #for option 5
        if course in self.student_courses:
            index = self.student_courses.index(course)
            self.student_grades[index] = new_grade
        else:
            print(f"Course {course} not found.")

   
   
    def remove_grade(self, course):        #for option 6
        if course in self.student_courses:
            index = self.student_courses.index(course)
            self.student_grades.pop(index)
            self.student_courses.pop(index)
        else:
            print(f"Course {course} not found.")
        

    
    def calculate_average_grade(self):
        self.average_grade = 0
        for grade in self.student_grades:
            self.average_grade += grade / len(self.student_grades)
        return self.average_grade

    
    
    def display_info(self):                        #for option 1: view student
        print(f"Name: {self.student_name}")
        print(f"Age: {self.student_age}")
        print(f"Courses: {self.student_courses}")
        print(f"Grades: {self.student_grades}")
        print(f"Average Grade: {self.calculate_average_grade()}")



    
    def to_dict(self):           #for option 7
        return {
            "Name": self.student_name,
            "Age": self.student_age,
            "Courses": self.student_courses,
            "Grades": self.student_grades,
            "Average Grade": self.calculate_average_grade()
        }
    


    





    
    
            



#student1 = Student("John", [45, 67], ["computer science", "Geography"], 18)       #ln 17, 18: tester lines
#student1.display_info()
