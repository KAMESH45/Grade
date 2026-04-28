class Student:
    def __init__(self, name):
        self.name = name
        self.marks = {}
        self.grades = {}


def validate_marks(mark):
    return 0 <= mark <= 100


def compute_grade(mark):
    if 90 <= mark <= 100:
        return "O"
    elif 80 <= mark < 90:
        return "A+"
    elif 70 <= mark < 80:
        return "A"
    elif 60 <= mark < 70:
        return "B+"
    elif 50 <= mark < 60:
        return "B"
    elif 40 <= mark < 50:
        return "C"
    else:
        return "F"


def enter_marks(student, subject, mark):
    if validate_marks(mark):
        student.marks[subject] = mark
        student.grades[subject] = compute_grade(mark)
    else:
        print("Invalid marks")


def reevaluate(student, subject, new_mark):
    if subject in student.marks:
        if validate_marks(new_mark):
            student.marks[subject] = new_mark
            student.grades[subject] = compute_grade(new_mark)
            print("Marks updated successfully")
        else:
            print("Invalid marks")
    else:
        print("Subject not found")


def generate_report(student):
    print("\nReport Card")
    print("Name:", student.name)
    for subject in student.marks:
        print(subject, ":", student.marks[subject], "-", student.grades[subject])


name = input("Enter student name: ")
s = Student(name)

n = int(input("Enter number of subjects: "))

for i in range(n):
    subject = input("Enter subject name: ")
    mark = int(input("Enter marks: "))
    enter_marks(s, subject, mark)

generate_report(s)

choice = input("\nDo you want re-evaluation? (yes/no): ")

if choice.lower() == "yes":
    subject = input("Enter subject for re-evaluation: ")
    new_mark = int(input("Enter new marks: "))
    reevaluate(s, subject, new_mark)

    generate_report(s)
