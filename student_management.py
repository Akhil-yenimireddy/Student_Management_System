# student_management.py

import json
import os

# File to store student data
DATA_FILE = "students_data.json"

# Load existing data or create empty
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    else:
        return []

# Save data to file
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Add new student
def add_student():
    data = load_data()
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    # Check for duplicate roll
    for student in data:
        if student["roll"] == roll:
            print("❌ Roll number already exists!")
            return

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course
    }
    data.append(student)
    save_data(data)
    print("✅ Student added successfully!\n")

# View all students
def view_students():
    data = load_data()
    if not data:
        print("No student records found.\n")
        return

    print("\n📋 Student List:")
    print("-" * 50)
    for student in data:
        print(f"Roll: {student['roll']} | Name: {student['name']} | Age: {student['age']} | Course: {student['course']}")
    print("-" * 50 + "\n")

# Search student by roll number
def search_student():
    data = load_data()
    roll = input("Enter Roll Number to search: ")
    for student in data:
        if student["roll"] == roll:
            print("\n🎓 Student Found:")
            print(f"Roll: {student['roll']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}\n")
            return
    print("❌ Student not found!\n")

# Update student record
def update_student():
    data = load_data()
    roll = input("Enter Roll Number to update: ")
    for student in data:
        if student["roll"] == roll:
            print("Leave blank if you don't want to change a field.")
            name = input(f"Enter new name ({student['name']}): ") or student['name']
            age = input(f"Enter new age ({student['age']}): ") or student['age']
            course = input(f"Enter new course ({student['course']}): ") or student['course']

            student["name"] = name
            student["age"] = age
            student["course"] = course

            save_data(data)
            print("✅ Student record updated!\n")
            return
    print("❌ Roll number not found!\n")

# Delete student record
def delete_student():
    data = load_data()
    roll = input("Enter Roll Number to delete: ")
    new_data = [s for s in data if s["roll"] != roll]

    if len(new_data) == len(data):
        print("❌ Student not found!\n")
    else:
        save_data(new_data)
        print("🗑️ Student record deleted!\n")

# Main menu
def main():
    while True:
        print("====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid option. Please try again.\n")

if __name__ == "__main__":
    main()
