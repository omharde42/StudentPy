"""
Problem Statement: Determine whether every opening bracket is closed in the
correct order.
Class & Topic: Bonus Python | Stacks - Valid Parentheses
Difficulty: Intermediate
Platform Style: LeetCode-style Solution class
Concepts Used: Stacks, matching pairs
Complexity: O(n) time and O(n) extra space
"""


class Solution:
    def isValid(self, text):
        matching_open = {")": "(", "]": "[", "}": "{"}
        opening = set(matching_open.values())
        stack = []

        for character in text:
            if character in matching_open:
                if not stack or stack.pop() != matching_open[character]:
                    return False
            elif character in opening:
                stack.append(character)
            else:
                return False

        return not stack


if __name__ == "__main__":
    print(Solution().isValid("({[]})"))

"""
Sample Input:
text = "({[]})"

Sample Output:
True
"""
