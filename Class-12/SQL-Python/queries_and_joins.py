"""
Problem Statement: Use SQLite to filter and sort records, join student and
result tables, and calculate grouped aggregate results.
Class & Topic: Class 12 | SQL with Python - Queries and Joins
Difficulty: Intermediate
Concepts Used: WHERE, ORDER BY, JOIN, GROUP BY, HAVING, COUNT, SUM, AVG, MAX, MIN
"""

import sqlite3


def main():
    with sqlite3.connect(":memory:") as connection:
        connection.executescript(
            """
            CREATE TABLE students (
                roll_number INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            );
            CREATE TABLE results (
                roll_number INTEGER NOT NULL,
                subject TEXT NOT NULL,
                marks REAL NOT NULL CHECK (marks BETWEEN 0 AND 100),
                PRIMARY KEY (roll_number, subject),
                FOREIGN KEY (roll_number) REFERENCES students (roll_number)
            );
            INSERT INTO students VALUES (1, 'Asha'), (2, 'Ben'), (3, 'Cara');
            INSERT INTO results VALUES
                (1, 'Math', 90), (1, 'Science', 80),
                (2, 'Math', 70), (2, 'Science', 75),
                (3, 'Math', 95);
            """
        )

        print("Filtered and sorted (marks >= 80):")
        for row in connection.execute(
            "SELECT roll_number, subject, marks FROM results "
            "WHERE marks >= ? ORDER BY marks DESC",
            (80,),
        ):
            print(row)

        print("Student-result JOIN:")
        for row in connection.execute(
            """
            SELECT students.name, results.subject, results.marks
            FROM students
            JOIN results ON students.roll_number = results.roll_number
            ORDER BY students.name, results.subject
            """
        ):
            print(row)

        print("Subject aggregates (groups with average >= 75):")
        for row in connection.execute(
            """
            SELECT subject, COUNT(*), SUM(marks), AVG(marks), MAX(marks), MIN(marks)
            FROM results
            GROUP BY subject
            HAVING AVG(marks) >= ?
            ORDER BY subject
            """,
            (75,),
        ):
            print(row)


if __name__ == "__main__":
    main()

"""
Sample Input:
No keyboard input; the example rows are created by the script.

Sample Output:
Filtered and sorted (marks >= 80):
(3, 'Math', 95.0)
(1, 'Math', 90.0)
(1, 'Science', 80.0)
Student-result JOIN:
('Asha', 'Math', 90.0)
('Asha', 'Science', 80.0)
('Ben', 'Math', 70.0)
('Ben', 'Science', 75.0)
('Cara', 'Math', 95.0)
Subject aggregates (groups with average >= 75):
('Math', 3, 255.0, 85.0, 95.0, 70.0)
('Science', 2, 155.0, 77.5, 80.0, 75.0)
"""
