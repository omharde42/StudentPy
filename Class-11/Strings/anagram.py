"""
Problem Statement: Check whether two phrases are anagrams, ignoring spaces
and letter case.
Class & Topic: Class 11 | Strings - Anagrams
Difficulty: Intermediate
Concepts Used: String normalization, sorting, input, comparison
"""


def normalize(phrase):
    """Keep letters and digits so punctuation and spaces do not affect a match."""
    return sorted(character.lower() for character in phrase if character.isalnum())


def main():
    first = input("Enter the first phrase: ")
    second = input("Enter the second phrase: ")

    if normalize(first) == normalize(second):
        print("The phrases are anagrams.")
    else:
        print("The phrases are not anagrams.")


if __name__ == "__main__":
    main()

"""
Sample Input:
Enter the first phrase: School master
Enter the second phrase: The classroom

Sample Output:
The phrases are anagrams.
"""
