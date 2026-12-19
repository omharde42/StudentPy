"""
Problem Statement: Merge two already sorted lists of integers into one sorted
list without sorting the combined result again.
Class & Topic: Class 11 | Lists - Merging Sorted Data
Difficulty: Intermediate
Concepts Used: Lists, indexes, loops, two-pointer algorithm
"""


def merge_sorted(first, second):
    """Merge in linear time by taking the smaller next value from either list."""
    merged = []
    first_index = second_index = 0

    while first_index < len(first) and second_index < len(second):
        if first[first_index] <= second[second_index]:
            merged.append(first[first_index])
            first_index += 1
        else:
            merged.append(second[second_index])
            second_index += 1

    # Add any values left after one input list has been fully consumed.
    merged.extend(first[first_index:])
    merged.extend(second[second_index:])
    return merged


def read_sorted_list(label):
    values = [int(value) for value in input(label).split()]
    if values != sorted(values):
        raise ValueError("Values must be entered in ascending order.")
    return values


def main():
    try:
        first = read_sorted_list("Enter sorted integers for list 1: ")
        second = read_sorted_list("Enter sorted integers for list 2: ")
    except ValueError as error:
        print("Invalid input:", error)
        return
    print("Merged list:", merge_sorted(first, second))


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter sorted integers for list 1: 1 4 9
Enter sorted integers for list 2: 2 3 10

Sample Output:
Merged list: [1, 2, 3, 4, 9, 10]
"""
