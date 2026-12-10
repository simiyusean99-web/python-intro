class Student:
    """One student: ID, name and a private dict of course grades."""

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}  
    
    def add_grade(self, course_code, score):
        score = float(score)
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")
        self._grades[course_code] = score

  
        return self._grades.get(course_code)

    
        if not self._grades:
            return 0.0
        return sum(self._grades.values()) / len(self._grades)

    def __repr__(self):
        return f"ID: {self.student_id} | {self.name} | GPA Avg: {self.get_average():.1f}%"


class Course:
    """One course: code, title and a list of enrolled Student objects."""

    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    
    def enroll_student(self, student):
        if student in self.enrolled_students:
            raise ValueError(f"{student.name} is already enrolled in {self.course_code}.")
        self.enrolled_students.append(student)

    def is_enrolled(self, student):
        return student in self.enrolled_students

   
    def get_class_average(self):
        scores = [s.get_grade(self.course_code) for s in self.enrolled_students
                  if s.get_grade(self.course_code) is not None]
        if not scores:
            return 0.0
        return sum(scores) / len(scores)

    def __repr__(self):
        return f"{self.course_code} - {self.title} ({len(self.enrolled_students)} enrolled)"


class StudentManager:
    """Holds all students and courses in dictionaries for fast lookup."""

    def __init__(self):
        self.students = {}   
        self.courses = {}     

    def add_student(self, student_id, name):
        if student_id in self.students:
            raise ValueError(f"Student ID {student_id} already exists.")
        student = Student(student_id, name)
        self.students[student_id] = student
        return student

    def create_course(self, course_code, title):
        if course_code in self.courses:
            raise ValueError(f"Course {course_code} already exists.")
        course = Course(course_code, title)
        self.courses[course_code] = course
        return course

   
    def _get_student(self, student_id):
        if student_id not in self.students:
            raise KeyError(f"No student with ID {student_id}.")
        return self.students[student_id]

    def _get_course(self, course_code):
        if course_code not in self.courses:
            raise KeyError(f"No course with code {course_code}.")
        return self.courses[course_code]

    def enroll_student(self, student_id, course_code):
        self._get_course(course_code).enroll_student(self._get_student(student_id))

   
    def record_grade(self, student_id, course_code, score):
        student = self._get_student(student_id)
        course = self._get_course(course_code)
        if not course.is_enrolled(student):
            raise ValueError(f"{student.name} is not enrolled in {course_code}.")
        student.add_grade(course_code, score)

    def get_top_student(self):
        if not self.students:
            return None
        return max(self.students.values(), key=lambda s: s.get_average())


# Interactive CLI menu

def main():
    manager = StudentManager()
    menu = """
===== Student Management System =====
1. Add student
2. Create course
3. Enroll student in course
4. Record grade
5. View all students
6. View course average
7. Show top student
0. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                sid = input("Student ID: ").strip()
                name = input("Name: ").strip()
                print("Added:", manager.add_student(sid, name))
            elif choice == "2":
                code = input("Course code: ").strip().upper()
                title = input("Course title: ").strip()
                print("Created:", manager.create_course(code, title))
            elif choice == "3":
                sid = input("Student ID: ").strip()
                code = input("Course code: ").strip().upper()
                manager.enroll_student(sid, code)
                print(f"Enrolled {sid} in {code}.")
            elif choice == "4":
                sid = input("Student ID: ").strip()
                code = input("Course code: ").strip().upper()
                score = float(input("Score (0-100): "))
                manager.record_grade(sid, code, score)
                print("Grade recorded.")
            elif choice == "5":
                if not manager.students:
                    print("No students yet.")
                for student in manager.students.values():
                    print(student)
            elif choice == "6":
                code = input("Course code: ").strip().upper()
                course = manager._get_course(code)
                print(f"{course.title} class average: {course.get_class_average():.1f}%")
            elif choice == "7":
                top = manager.get_top_student()
                print("Top student:", top if top else "No students yet.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option, try again.")
        except (ValueError, KeyError) as error:
            
            print("Error:", error)


if __name__ == "__main__":
    main()
