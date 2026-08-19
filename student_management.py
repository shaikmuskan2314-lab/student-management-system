import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL
)
""")

conn.commit()

while True:
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        course = input("Enter student course: ")

        cursor.execute(
            "INSERT INTO students (name, age, course) VALUES (?, ?, ?)",
            (name, age, course)
        )

        conn.commit()
        print("Student added successfully!")

    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        if len(students) == 0:
            print("No students found.")
        else:
            print("\nStudent List:")

            for student in students:
                print("ID:", student[0])
                print("Name:", student[1])
                print("Age:", student[2])
                print("Course:", student[3])
                print("----------------")

    elif choice == "3":
        student_id = int(input("Enter student ID to update: "))

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")

        cursor.execute(
            "UPDATE students SET name = ?, age = ?, course = ? WHERE id = ?",
            (name, age, course, student_id)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Student updated successfully!")
        else:
            print("Student ID not found.")

    elif choice == "4":
        student_id = int(input("Enter student ID to delete: "))

        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Student deleted successfully!")
        else:
            print("Student ID not found.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")

conn.close()