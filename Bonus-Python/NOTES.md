# Bonus Python: Competitive-Programming Practice

This guide is for practice beyond the school examples. It assumes familiarity
with functions, lists, dictionaries, and loops. Work through the existing
solutions in stages: understand the problem summary, predict the output, trace
the algorithm, then run and modify the code.

Platform problem names and links below are pointers to the official
descriptions. The short prompts here are original summaries; they are not
reproductions of platform statements.

## Existing LeetCode-style solutions

LeetCode-style files expose a `Solution` class with a method, similar to the
platform's expected interface.

| Challenge | Practice goal |
|---|---|
| [Two Sum](LeetCode-Style/two_sum.py) · [LeetCode](https://leetcode.com/problems/two-sum/) | Find two values for a target using a one-pass dictionary. |
| [Merge Intervals](LeetCode-Style/merge_intervals.py) · [LeetCode](https://leetcode.com/problems/merge-intervals/) | Sort ranges and combine overlapping ranges. |
| [Coin Change](LeetCode-Style/coin_change.py) · [LeetCode](https://leetcode.com/problems/coin-change/) | Use dynamic programming to minimize the number of choices. |
| [Longest Unique Substring](LeetCode-Style/longest_unique_substring.py) · [LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Maintain a sliding window with no repeated characters. |

## Existing HackerRank-style solutions

HackerRank-style programs generally parse standard input and print the answer.
Understand the input format before adapting any algorithm.

| Challenge | Practice goal |
|---|---|
| [Frequency Queries](HackerRank-Style/frequency_queries.py) · [HackerRank](https://www.hackerrank.com/challenges/frequency-queries/) | Keep value counts and frequency-of-frequency counts consistent. |
| [Array Range Updates](HackerRank-Style/array_range_updates.py) · [HackerRank](https://www.hackerrank.com/challenges/crush/) | Represent range additions with a difference array and prefix sum. |
| [Graph Reach](HackerRank-Style/graph_reach.py) · [HackerRank](https://www.hackerrank.com/challenges/bfsshortreach/) | Traverse a graph with breadth-first search. |
| [Minimum Swaps](HackerRank-Style/minimum_swaps.py) · [HackerRank](https://www.hackerrank.com/challenges/minimum-swaps-2/) | Track element positions while placing values into sorted order. |

## More famous problems to study

Try each prompt before opening the linked official problem. Start with a
working solution, then consider constraints and complexity. Not every
challenge needs a complicated algorithm; the goal is to justify the choice.

### LeetCode

1. [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/):
   decide whether brackets close in the correct order. **Hint:** a stack.
   **Target:** `O(n)` time and `O(n)` space.
2. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/):
   build each position's product without multiplying the value at that
   position. **Hint:** prefix and suffix products; handle zeros without
   division. **Target:** `O(n)` time.
3. [Number of Islands](https://leetcode.com/problems/number-of-islands/):
   count connected land regions in a grid. **Hint:** DFS/BFS and mark each
   visited cell so it is not processed again. **Target:** `O(rows * columns)`.
4. [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/):
   find water held between vertical bars. **Hint:** compare left/right
   boundaries; solve with prefix maxima first, then reduce extra space with
   two pointers.
5. [Word Break](https://leetcode.com/problems/word-break/):
   determine whether a string can be segmented into dictionary words.
   **Hint:** dynamic programming over string prefixes.
6. [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/):
   maximize profit from one buy and one later sell. **Hint:** track the
   minimum price seen so far.
7. [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/):
   compare text while ignoring the specified characters and case. **Hint:**
   normalize first or use two pointers.
8. [3Sum](https://leetcode.com/problems/3sum/): find unique triples that sum
   to zero. **Hint:** sort, then use two pointers and skip duplicates.
9. [Container With Most Water](https://leetcode.com/problems/container-with-most-water/):
   choose two boundaries that hold the most water. **Hint:** move the shorter
   boundary inward.
10. [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/):
    combine sorted values in place. **Hint:** fill from the end to avoid
    overwriting values that have not been compared.
11. [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/):
    compact unique sorted values in place. **Hint:** use a write position.
12. [Majority Element](https://leetcode.com/problems/majority-element/):
    find a value occurring more than half the time. **Hint:** compare a
    frequency map with the Boyer-Moore voting method.
13. [Rotate Array](https://leetcode.com/problems/rotate-array/): rotate values
    by `k` positions. **Hint:** reduce `k` modulo the length; compare slicing
    with the reversal method.
14. [Binary Search](https://leetcode.com/problems/binary-search/): find a
    target in sorted data. **Hint:** maintain a half-open or closed interval
    consistently.
15. [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/):
    reverse pointers in a singly linked list. **Hint:** keep previous,
    current, and next references.

### HackerRank

1. [New Year Chaos](https://www.hackerrank.com/challenges/new-year-chaos/):
   count how many adjacent forward moves produced a queue, or recognize when
   a person moved too far. **Hint:** use the constraint on each person's
   maximum movement to bound the inversion count.
2. [Sherlock and Anagrams](https://www.hackerrank.com/challenges/sherlock-and-anagrams/):
   count pairs of substrings that have the same character multiset.
   **Hint:** group substrings by a canonical character-count signature.
3. [Making Anagrams](https://www.hackerrank.com/challenges/making-anagrams/):
   find the minimum removals needed to make two strings anagrams. **Hint:**
   compare character frequencies.
4. [Contacts](https://www.hackerrank.com/challenges/contacts/):
   support adding words and counting words with a prefix. **Hint:** a trie
   stores prefix counts.
5. [The Maximum Subarray](https://www.hackerrank.com/challenges/maximum-subarray/):
   find best contiguous and non-contiguous sums. **Hint:** Kadane's algorithm
   handles the contiguous case; account for all-negative input.
6. [Arrays: Left Rotation](https://www.hackerrank.com/challenges/array-left-rotation/):
   rotate an array to the left. **Hint:** reduce the rotation count modulo
   array length and use slicing or modular indexing.
7. [2D Array - DS](https://www.hackerrank.com/challenges/2d-array/):
   find the greatest hourglass sum in a grid. **Hint:** enumerate only valid
   top-left positions.
8. [Ransom Note](https://www.hackerrank.com/challenges/ctci-ransom-note/):
   decide whether one word collection can be formed from another.
   **Hint:** compare word frequencies, including duplicate words.
9. [Two Strings](https://www.hackerrank.com/challenges/two-strings/):
   determine whether two strings share a character. **Hint:** intersect their
   character sets.
10. [Bubble Sort](https://www.hackerrank.com/challenges/ctci-bubble-sort/):
    sort values and count swaps. **Hint:** relate adjacent swaps to
    inversions.
11. [Common Child](https://www.hackerrank.com/challenges/common-child/):
    find the longest common subsequence of two strings. **Hint:** dynamic
    programming over pairs of prefixes.
12. [Ice Cream Parlor](https://www.hackerrank.com/challenges/icecream-parlor/):
    find two costs that sum to a budget. **Hint:** use a map from cost to
    previously seen positions.
13. [Balanced Brackets](https://www.hackerrank.com/challenges/balanced-brackets/):
    check whether nested brackets match. **Hint:** push opening brackets on a
    stack and validate each closer.
14. [Fraudulent Activity Notifications](https://www.hackerrank.com/challenges/fraudulent-activity-notifications/):
    compare spending with a trailing-window median. **Hint:** maintain a
    frequency structure for the window rather than sorting it each day.
15. [Climbing the Leaderboard](https://www.hackerrank.com/challenges/climbing-the-leaderboard/):
    rank scores against an existing leaderboard. **Hint:** remove duplicate
    scores and use binary search.

These are practice recommendations, not a measured ranking. LeetCode's
[Top Interview 150 study plan](https://leetcode.com/studyplan/top-interview-150/)
and HackerRank's
[Interview Preparation Kit](https://www.hackerrank.com/interview/interview-preparation-kit)
organize many of these problem-solving patterns by topic.

## How to get unstuck

- Write a tiny example and manually trace every state change.
- Ask whether a list scan, hash map, set, stack, queue, or graph matches the
  operations the task needs.
- Check empty input, one item, duplicates, negative values, and maximum-size
  input where relevant.
- State time and auxiliary-space complexity and explain what each variable
  represents.
- Compare your implementation to the platform's exact input and output
  requirements; these can differ from the examples in this repository.

These challenges are for learning. Read each platform's current constraints
and rules before submitting a solution.
