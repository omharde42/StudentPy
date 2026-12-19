"""
Problem Statement: Create a menu-driven student record file that supports
adding, displaying, searching, updating, and deleting records using pickle.
Class & Topic: Class 12 | File Handling - Binary Files
Difficulty: Complex
Concepts Used: pickle, binary files, dictionaries, CRUD, exception handling

Only open pickle files created by this program or another trusted source.
Untrusted pickle data can execute code when it is loaded.
"""

import pickle
from pathlib import Path

RECORDS_FILE = Path("student_records.dat")


def load_records():
    """Load the list from a trusted local file, or start with no records."""
    if not RECORDS_FILE.exists():
        return []
    try:
        with RECORDS_FILE.open("rb") as file:
            records = pickle.load(file)
    except (EOFError, pickle.UnpicklingError) as error:
        raise ValueError("The record file is empty or damaged.") from error
    if not isinstance(records, list):
        raise ValueError("The record file does not contain a student list.")
    return records


def save_records(records):
    """Write all records in binary mode so pickle preserves their structure."""
    with RECORDS_FILE.open("wb") as file:
        pickle.dump(records, file)


def add_record(records):
    roll_number = input("Roll number: ").strip()
    if not roll_number or any(row["roll_number"] == roll_number for row in records):
        print("Roll number must be non-empty and unique.")
        return
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    records.append({"roll_number": roll_number, "name": name})
    save_records(records)
    print("Record added.")


def display_records(records):
    if not records:
        print("No student records.")
        return
    for row in records:
        print(f'{row["roll_number"]}: {row["name"]}')


def find_record(records, roll_number):
    return next((row for row in records if row["roll_number"] == roll_number), None)


def main():
    try:
        records = load_records()
    except ValueError as error:
        print("Cannot read records:", error)
        return

    while True:
        print("\n1. Add  2. Display  3. Search  4. Update  5. Delete  6. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_record(records)
        elif choice == "2":
            display_records(records)
        elif choice == "3":
            roll_number = input("Roll number to find: ").strip()
            record = find_record(records, roll_number)
            print(record if record else "Record not found.")
        elif choice == "4":
            roll_number = input("Roll number to update: ").strip()
            record = find_record(records, roll_number)
            if record:
                name = input("New student name: ").strip()
                if name:
                    record["name"] = name
                    save_records(records)
                    print("Record updated.")
                else:
                    print("Name cannot be empty.")
            else:
                print("Record not found.")
        elif choice == "5":
            roll_number = input("Roll number to delete: ").strip()
            record = find_record(records, roll_number)
            if record:
                records.remove(record)
                save_records(records)
                print("Record deleted.")
            else:
                print("Record not found.")
        elif choice == "6":
            break
        else:
            print("Choose a number from 1 to 6.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
12
Asha
2
6

Sample Output:
Record added.
12: Asha
"""
