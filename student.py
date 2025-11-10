student_grades = {  }

def add_student(name,grade):
    student_grades[name] = grade


    print(f"added{name} with a {grade}")

def update_student(name, grade) :
    if name in student_grades:
        student_grades[name] = grade
        print(f"{name} with marks are updated {grade}")

    else:
        print(f"{name} is not fount!")

def delete_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has been succesfully deleted")
    else:
        print(f"{name} is not fount!")

def display_all_student():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name} : {grade}")
    else:
        print("no student fount/added")

def main():
    while True:

        print("\n student grades management system")
        print("1. add student")
        print("2. update student info.")
        print("3. delete student info.")
        print("4. view student info.")
        print("5. exit ")

        choice = int (input("enter your choice  = "))
        if choice == 1:
            name = input("enter student name = ")
            grade = int(input("enter student grade = "))
            add_student(name, grade)

        elif choice == 2:
            name = input("enter student name = ")
            grade = int(input("enter student grade = "))
            update_student(name, grade)

        elif choice == 3:
            name = input("enter student name = ")
            delete_student(name)

        elif choice == 4:
            display_all_student()

        elif choice == 5:
            print("closing the program")
            break

        else:
            print("invalid input/choice")

if __name__=='__main__':
    main()