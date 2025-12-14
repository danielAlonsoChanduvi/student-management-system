from student import Student

class StudentManager:
    """ Class to manage a collection of student."""

    def __init__(self):
        self.students = []

    def add_student(self, dni, lastname, name=None, age=None):
        if self.find_student_by_dni(dni):
            print(f"❌ Student with DNI {dni} already exists.")
            return False
        
        new_student = Student(dni, lastname, name, age)
        self.students.append(new_student)
        print(f"✅ Student {lastname} added successfully!")
        return True
    
    def edit_student(self, dni, lastname=None, name=None, age=None):
        student = self.find_student_by_dni(dni)
        if student:
            student.update_info(name, lastname, age)
            print(f"✅ Student with DNI {dni} updated successfully!")
            return True
        else:
            print(f"❌ No student found with DNI {dni}.")
            return False


    def remove_student(self, dni):
        student = self.find_student_by_dni(dni)
        if student:
            self.students.remove(student)
            print(f"✅ Student with DNI {dni} removed successfully!")
            return True
        else:
            print(f"❌ No student found with DNI {dni}.")
            return False


    def list_students(self):
        """List all students."""
        if not self.students:
            print("📭 No students in the list.")
            return
        print("\n" + "="*50)
        print("📋 Student List:")
        print("="*50)

        for i, student in enumerate(self.students, 1):
            print(f"{i}. {student}")
        
        print("="*50)
        print(f"Total students: {len(self.students)}")

    def find_student_by_dni(self, dni):
        for student in self.students:
            if student.dni == dni:
                return student
        return None

    def find_student_by_lastname(self, lastname):
        return [student for student in self.students if student.lastname.lower() == lastname.lower()]