"""Question 036: Why can floating-point be imprecise?

Level: Advanced
Topic: Types, Values, and Operators
Matching explanation: limitless/notes/types_and_operators/036_why_can_floating_point_be_imprecise.md

Run this example and explain its output.
"""

from decimal import Decimal
print(Decimal("0.1") + Decimal("0.2"))
