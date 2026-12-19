"""
Problem Statement: Validate a student's name and marks, handling invalid
numeric input and marks outside the permitted range.
Class & Topic: Class 12 | Exception Handling - Input Validation
Difficulty: Intermediate
Concepts Used: try, except, else, finally, type conversion, validation
"""


def main():
    try:
        name = input("Enter student name: ").strip()
        if not name:
            raise ValueError("Student name cannot be empty.")

        marks = float(input("Enter marks from 0 to 100: "))
        if not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100.")
    except ValueError as error:
        # ValueError covers invalid numeric text and the range checks above.
        print("Invalid student details:", error)
    else:
        # This block runs only after every validation has succeeded.
        result = "Pass" if marks >= 40 else "Needs improvement"
        print(f"{name}: {marks:g} marks - {result}")
    finally:
        print("Student input check complete.")


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter student name: Isha
Enter marks from 0 to 100: 82

Sample Output:
Isha: 82 marks - Pass
Student input check complete.
"""
