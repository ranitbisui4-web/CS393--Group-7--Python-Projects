students ={}

student_fields = {
    "Name": str,
    "Age": float,
    "Department": str,
    "CGPA": float
}


def add_student():
    roll = int(input("Enter Student Roll number:- "))
    if roll in students:
        print("\nStudent Already Exist")
        return
    print(f"Student assigned Roll Number Is: {roll}")

    students[roll] = {}
    for field, field_type in student_fields.items():
        value = field_type(input(f"Enter Student {field}:- "))
        students[roll][field] = value


def search_student():
    roll = int(input("Enter Student Roll number:- "))
    if roll not in students:
        print("\nStudent Not Found")
        return
    print(f"Student Details for Roll Number {roll}:")
    for field, value in students[roll].items():
        print(f"{field}: {value}")

def view_all_students():
    if not students:
        print("\nNo Students Found")
        return

    print("\n========== All Students ==========")

    for roll, details in students.items():
        print(f"\nRoll Number: {roll}")
        for field, value in details.items():
            print(f"{field}: {value}")
        print("----------------------------------")

def update_student():
    roll = int(input("Enter Student Roll number:- "))
    if roll not in students:
        print("\nStudent Not Found")
        return
    print(f"Updating Student Details for Roll Number {roll}:")
    for field, field_type in student_fields.items():
        value = field_type(input(f"Enter Student {field} (current: {students[roll][field]}): "))
        students[roll][field] = value

def delete_student():
    roll = int(input("Enter Student Roll number:- "))
    if roll not in students:
        print("\nStudent Not Found")
        return
    del students[roll]
    print(f"Student with Roll Number {roll} has been deleted.")


def main():
    while True:
        print("\nStudent Management System\n")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. View All Students")
        print("6. Exit\n")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            search_student()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            view_all_students()
        elif choice == '6':
            print("\nExiting the program.\n")
            break
        else:
            print("\nInvalid choice. Please try again.\n")
main()