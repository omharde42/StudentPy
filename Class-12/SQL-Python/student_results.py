"""
Problem Statement: Create a menu-driven student result database that adds,
lists, searches, updates, and deletes student marks.
Class & Topic: Class 12 | SQL with Python - Student Result Database
Difficulty: Complex
Concepts Used: sqlite3, persistent storage, CRUD, constraints, validation
"""

import sqlite3

DATABASE = "student_results.db"


def create_table(connection):
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS students (
            roll_number INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100)
        )
        """
    )


def read_marks():
    try:
        marks = float(input("Marks (0-100): "))
    except ValueError:
        print("Marks must be a number.")
        return None
    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return None
    return marks


def add_student(connection):
    try:
        roll_number = int(input("Roll number: "))
        name = input("Student name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return
        marks = read_marks()
        if marks is None:
            return
        connection.execute(
            "INSERT INTO students (roll_number, name, marks) VALUES (?, ?, ?)",
            (roll_number, name, marks),
        )
        connection.commit()
        print("Student added.")
    except ValueError:
        print("Roll number must be an integer.")
    except sqlite3.IntegrityError as error:
        print("Could not add student:", error)


def list_students(connection):
    rows = connection.execute(
        "SELECT roll_number, name, marks FROM students ORDER BY roll_number"
    ).fetchall()
    if not rows:
        print("No student records.")
        return
    for row in rows:
        print(f"Roll {row[0]} | {row[1]} | {row[2]:g} marks")


def main():
    with sqlite3.connect(DATABASE) as connection:
        create_table(connection)
        while True:
            print("\n1. Add  2. List  3. Search  4. Update marks")
            print("5. Delete  6. Class average  7. Exit")
            choice = input("Choose an option: ").strip()

            if choice == "1":
                add_student(connection)
            elif choice == "2":
                list_students(connection)
            elif choice == "3":
                try:
                    roll_number = int(input("Roll number to search: "))
                except ValueError:
                    print("Roll number must be an integer.")
                    continue
                row = connection.execute(
                    "SELECT roll_number, name, marks FROM students "
                    "WHERE roll_number = ?",
                    (roll_number,),
                ).fetchone()
                print(row if row else "Student not found.")
            elif choice == "4":
                try:
                    roll_number = int(input("Roll number to update: "))
                except ValueError:
                    print("Roll number must be an integer.")
                    continue
                marks = read_marks()
                if marks is None:
                    continue
                cursor = connection.execute(
                    "UPDATE students SET marks = ? WHERE roll_number = ?",
                    (marks, roll_number),
                )
                connection.commit()
                print("Marks updated." if cursor.rowcount else "Student not found.")
            elif choice == "5":
                try:
                    roll_number = int(input("Roll number to delete: "))
                except ValueError:
                    print("Roll number must be an integer.")
                    continue
                cursor = connection.execute(
                    "DELETE FROM students WHERE roll_number = ?", (roll_number,)
                )
                connection.commit()
                print("Student deleted." if cursor.rowcount else "Student not found.")
            elif choice == "6":
                row = connection.execute("SELECT AVG(marks) FROM students").fetchone()
                print("Class average:", f"{row[0]:.2f}" if row[0] is not None else "no records")
            elif choice == "7":
                break
            else:
                print("Choose a number from 1 to 7.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
12
Isha
88
2
7

Sample Output:
Student added.
Roll 12 | Isha | 88 marks
"""
