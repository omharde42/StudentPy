"""Question: Convert a temperature in Celsius to Fahrenheit.

Solution: See the implementation below.
Explanation: Apply F = C × 9/5 + 32 and return the converted numeric value.
Why useful: It checks basic arithmetic and clear function interfaces.
"""

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

print(celsius_to_fahrenheit(25))
