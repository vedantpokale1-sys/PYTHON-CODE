# Student Records using File Handling

def add_student():
    name = input("Enter student name: ")
    marks = input("Enter marks: ")

    with open("students.txt", "a") as file:
        file.write(name + "," + marks + "\n")

    print("Student record added successfully.")


def view_students():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()

            if len(data) == 0:
                print("No records found.")
            else:
                print("\n--- Student Records ---")
                for line in data:
                    name, marks = line.strip().split(",")
                    print("Name:", name, "| Marks:", marks)

    except FileNotFoundError:
        print("No file found. Please add records first.")


def search_student():
    search_name = input("Enter student name to search: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            for line in file:
                name, marks = line.strip().split(",")

                if name.lower() == search_name.lower():
                    print("Record Found!")
                    print("Name:", name)
                    print("Marks:", marks)
                    found = True
                    break

        if found == False:
            print("Student not found.")

    except FileNotFoundError:
        print("No file found. Please add records first.")


while True:
    print("\n--- Student Record System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
