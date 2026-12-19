"""
Problem Statement: Read a text file and count the occurrences of each vowel.
Class & Topic: Class 12 | File Handling - Text Processing
Difficulty: Beginner
Concepts Used: File reading, dictionaries, loops, exception handling
"""


def count_vowels(text):
    """Return vowel counts without treating uppercase and lowercase differently."""
    counts = {vowel: 0 for vowel in "aeiou"}
    for character in text.lower():
        if character in counts:
            counts[character] += 1
    return counts


def main():
    filename = input("Enter the text filename: ")
    try:
        # UTF-8 keeps text decoding consistent across common platforms.
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print("File not found. Check the filename and try again.")
        return

    counts = count_vowels(text)
    print("Vowel counts:", counts)
    print("Total vowels:", sum(counts.values()))


if __name__ == "__main__":
    main()

"""
Sample Input:
Assume notes.txt contains: Education is useful.
Enter the text filename: notes.txt

Sample Output:
Vowel counts: {'a': 1, 'e': 2, 'i': 2, 'o': 1, 'u': 3}
Total vowels: 9
"""
