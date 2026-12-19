"""
Problem Statement: Save student marks in a CSV file, read the records back,
and display students who scored at least a chosen mark.
Class & Topic: Class 12 | File Handling - CSV
Difficulty: Intermediate
Concepts Used: csv.reader, csv.writer, headers, numeric conversion, filtering
"""

import csv

CSV_FILE = "student_marks.csv"
HEADERS = ("roll_number", "name", "marks")


def write_sample_records(records):
    """Write one header row followed by records using the CSV module."""
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADERS)
        writer.writerows(records)


def read_records():
    """Convert CSV mark strings back into numbers for reliable comparisons."""
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        header = next(reader, None)
        if tuple(header or ()) != HEADERS:
            raise ValueError("CSV file has a missing or unexpected header.")
        records = []
        for row in reader:
            if len(row) != 3:
                raise ValueError("Every CSV row must contain three fields.")
            records.append(
                {"roll_number": row[0], "name": row[1], "marks": float(row[2])}
            )
        return records


def main():
    records = [
        ("11", "Asha", 88),
        ("12", "Ravi", 74),
        ("13", "Noor", 96),
    ]
    write_sample_records(records)
    try:
        saved_records = read_records()
        minimum = float(input("Show students scoring at least: "))
    except (OSError, ValueError) as error:
        print("Could not process student records:", error)
        return

    print("Matching students:")
    for student in saved_records:
        if student["marks"] >= minimum:
            print(
                f'{student["roll_number"]}: {student["name"]} '
                f'({student["marks"]:g})'
            )


if __name__ == "__main__":
    main()

"""
Sample Input:
Show students scoring at least: 80

Sample Output:
Matching students:
11: Asha (88)
13: Noor (96)
"""
