"""
Problem Statement: Find the length of the longest substring that contains no
repeated characters.
Class & Topic: Bonus Python | Sliding Window - Unique Substring
Difficulty: Complex
Platform Style: LeetCode-style Solution class
Concepts Used: Strings, dictionaries, sliding window, indexes
Complexity: O(n) time and O(k) space for k distinct characters
"""


class Solution:
    def lengthOfLongestSubstring(self, text):
        last_seen = {}
        window_start = 0
        longest = 0

        for index, character in enumerate(text):
            if character in last_seen and last_seen[character] >= window_start:
                # Move past the previous copy; never move the window backwards.
                window_start = last_seen[character] + 1
            last_seen[character] = index
            longest = max(longest, index - window_start + 1)

        return longest


if __name__ == "__main__":
    print(Solution().lengthOfLongestSubstring("abcabcbb"))

"""
Sample Input:
text = "abcabcbb"

Sample Output:
3
"""
