"""
Problem Statement: Implement a menu-driven first-in, first-out queue with
enqueue, dequeue, front, and display operations.
Class & Topic: Class 12 | Data Structures - Queue
Difficulty: Intermediate
Concepts Used: Lists, FIFO order, loops, empty-queue checks
"""


def main():
    queue = []
    while True:
        print("\n1. Enqueue  2. Dequeue  3. Front  4. Display  5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            value = input("Value to add: ")
            queue.append(value)  # New values join at the back of the queue.
            print("Added:", value)
        elif choice == "2":
            if queue:
                print("Removed:", queue.pop(0))  # The oldest item leaves first.
            else:
                print("Queue is empty.")
        elif choice == "3":
            print("Front:", queue[0] if queue else "Queue is empty.")
        elif choice == "4":
            print("Front to back:", queue if queue else "Queue is empty.")
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()

"""
Sample Input:
1
first
2
5

Sample Output:
Added: first
Removed: first
"""
