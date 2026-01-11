import json
import os

FILE_NAME = "students.json"

# ------------------ File Handling ------------------
def load_students():
    """Load student data from JSON file"""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_students(students):
    """Save student data into JSON file"""
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# ------------------ Core Functions ------------------
def add_student(students):
    print("\n--- Add Student ---")
    roll = input("Enter Roll No: ").strip()

    # Check duplicate roll number
    for s in students:
        if s["roll"] == roll:
            print("❌ Roll No already exists!")
            return

    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()
    marks = input("Enter Marks: ").strip()

    student = {
        "roll": roll,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }

    students.append(student)
    save_students(students)
    print("✅ Student Added Successfully!")

def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("⚠️ No student records found!")
        return

    print(f"{'Roll':<10}{'Name':<20}{'Age':<10}{'Course':<15}{'Marks':<10}")
    print("-" * 65)
    for s in students:
        print(f"{s['roll']:<10}{s['name']:<20}{s['age']:<10}{s['course']:<15}{s['marks']:<10}")

def search_student(students):
    print("\n--- Search Student ---")
    roll = input("Enter Roll No to Search: ").strip()

    for s in students:
        if s["roll"] == roll:
            print("\n✅ Student Found:")
            print(s)
            return
    print("❌ Student Not Found!")

def update_student(students):
    print("\n--- Update Student ---")
    roll = input("Enter Roll No to Update: ").strip()

    for s in students:
        if s["roll"] == roll:
            print("✅ Student Found. Enter new details (leave blank to keep old value).")

            new_name = input(f"Enter Name [{s['name']}]: ").strip()
            new_age = input(f"Enter Age [{s['age']}]: ").strip()
            new_course = input(f"Enter Course [{s['course']}]: ").strip()
            new_marks = input(f"Enter Marks [{s['marks']}]: ").strip()

            if new_name: s["name"] = new_name
            if new_age: s["age"] = new_age
            if new_course: s["course"] = new_course
            if new_marks: s["marks"] = new_marks

            save_students(students)
            print("✅ Student Updated Successfully!")
            return

    print("❌ Student Not Found!")

def delete_student(students):
    print("\n--- Delete Student ---")
    roll = input("Enter Roll No to Delete: ").strip()

    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            save_students(students)
            print("✅ Student Deleted Successfully!")
            return

    print("❌ Student Not Found!")

# ------------------ Main Menu ------------------
def menu():
    students = load_students()

    while True:
        print("\n========== Student Management System ==========")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("==============================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("✅ Exiting... Thank you!")
            break
        else:
            print("❌ Invalid Choice! Please enter 1-6.")

# Run Program
if __name__ == "__main__":
    menu()
