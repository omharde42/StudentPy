"""Question: Sort a list using insertion sort.

Solution: See the implementation below.
Explanation: Grow a sorted prefix by shifting larger values right to insert each new value.
Why useful: It demonstrates a simple in-place sorting method and why algorithm choice matters for large inputs.
"""

def insertion_sort(values):
    result = values[:]
    for index in range(1, len(result)):
        value = result[index]
        position = index
        while position > 0 and result[position - 1] > value:
            result[position] = result[position - 1]
            position -= 1
        result[position] = value
    return result

print(insertion_sort([5, 2, 4, 1]))
