"""Question: Use a property to prevent setting a percentage outside 0–100.

Solution: See the implementation below.
Explanation: A property setter centralizes validation while preserving convenient attribute syntax.
Why useful: It tests encapsulation and how to maintain an object invariant.
"""

class Score:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not 0 <= new_value <= 100:
            raise ValueError("score must be between 0 and 100")
        self._value = new_value

print(Score(87).value)
