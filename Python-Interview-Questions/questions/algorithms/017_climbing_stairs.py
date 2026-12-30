"""Question: Count ways to climb n stairs when each move is one or two steps.

Solution: See the implementation below.
Explanation: The number of ways to reach n is the sum of the ways to reach n-1 and n-2.
Why useful: It introduces recurrence relations and constant-space dynamic programming.
"""

def climb_ways(steps):
    if steps < 0:
        return 0
    one_step, two_steps = 1, 0
    for _ in range(steps):
        one_step, two_steps = one_step + two_steps, one_step
    return one_step

print(climb_ways(5))
