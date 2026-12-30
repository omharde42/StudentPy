"""
Problem Statement: Return a valid character order inferred from a sorted list
of words in an alien language.
Class & Topic: Bonus Python | Graphs - Alien Dictionary
Difficulty: Complex
Platform Style: LeetCode-style Solution class
Concepts Used: Graphs, topological sorting, in-degree counts
Complexity: O(C + U + E log U) time and O(U + E) space, where C is the
total number of characters, U is the number of unique letters, and E is
the number of ordering constraints.
"""

from collections import deque


class Solution:
    def alienOrder(self, words):
        graph = {character: set() for word in words for character in word}
        in_degree = {character: 0 for character in graph}

        for first, second in zip(words, words[1:]):
            for left, right in zip(first, second):
                if left != right:
                    if right not in graph[left]:
                        graph[left].add(right)
                        in_degree[right] += 1
                    break
            else:
                if len(first) > len(second):
                    return ""

        ready = deque(
            character
            for character in graph
            if in_degree[character] == 0
        )
        order = []

        while ready:
            character = ready.popleft()
            order.append(character)

            for neighbor in sorted(graph[character]):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    ready.append(neighbor)

        if len(order) != len(graph):
            return ""
        return "".join(order)


if __name__ == "__main__":
    sample_words = ["wrt", "wrf", "er", "ett", "rftt"]
    print(Solution().alienOrder(sample_words))

"""
Sample Input:
words = ["wrt", "wrf", "er", "ett", "rftt"]

Sample Output:
"wertf"
"""
