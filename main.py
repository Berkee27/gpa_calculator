from student import Student
def main():
    print("=== GPA CALCULATOR ===")
    students_list = []

    while True:
        print("1. Add Student")
        print("2. List the students and averages")
        print("3. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            first_name = input("Enter your first name: ")
            last_name = input("Enter your last name: ")

            new_student = Student(first_name, last_name)

            while True:
                grade_input = input(f"enter note for {first_name} \n press q for quit ")
                if grade_input.lower() == "q":
                    break

                try:
                    grade = float(grade_input)
                    new_student.add_grade(grade)
                except ValueError:
                     print("Invalid input")
            students_list.append(new_student)
            print(f"Succesfully added {new_student.first_name} {new_student.last_name}")
        elif choice == "2":
            if not students_list:
                print("No any student yet")
            else:
                print("\n --- Student Lists and Status ---")
                for student in students_list:
                    print(student)
                print("-------------------------------------")

        elif choice == "3":
            print(" Exiting...")
            break

        else:
            print("Invalid input Please try again")
if __name__ == "__main__":
    main()

