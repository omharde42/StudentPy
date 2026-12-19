"""
Problem Statement: Implement a menu-driven stack with push, pop, peek, and
display operations.
Class & Topic: Class 12 | Data Structures - Stack
Difficulty: Intermediate
Concepts Used: Lists, LIFO order, loops, empty-stack checks
"""


def main():
    stack = []
    while True:
        print("\n1. Push  2. Pop  3. Peek  4. Display  5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            value = input("Value to push: ")
            stack.append(value)  # The end of the list is the top of the stack.
            print("Pushed:", value)
        elif choice == "2":
            if stack:
                print("Popped:", stack.pop())
            else:
                print("Stack is empty.")
        elif choice == "3":
            print("Top:", stack[-1] if stack else "Stack is empty.")
        elif choice == "4":
            print("Bottom to top:", stack if stack else "Stack is empty.")
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
book
3
2
5

Sample Output:
Pushed: book
Top: book
Popped: book
"""
