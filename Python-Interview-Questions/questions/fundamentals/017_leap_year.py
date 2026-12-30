"""Question: Check whether a year is a leap year.

Solution: See the implementation below.
Explanation: A year is leap when divisible by 400, or divisible by 4 but not by 100.
Why useful: It is a compact test of compound Boolean conditions and boundary rules.
"""

def is_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

print(is_leap_year(2000), is_leap_year(1900))
