"""
Q. Check leap year
A. A year is a leap year if:
    It is divisible by 4
    BUT if it is divisible by 100, then it must also be divisible by 400
-------------------------------------------------------------------------
Step 1:
        If year is divisible by 4 → ✅ Leap year
Step 2:
        If divisible by 4 and not divisible by 100 → ✅ Leap year
Step 3:
        If divisible by 100 → check 400
        Divisible by 400 → ✅ Leap year
        Else → ❌ Not leap year
---------------------------------------------------------------------------
⏱️ Real-world reason (the WHY)
        A year is not exactly 365 days.
        Actual Earth year ≈ 365.2422 days
        We add 1 extra day every 4 years to adjust
If we add:
        * 1 day every 4 years → too many extra days. Error builds up slowly over centuries.
        * Our calendar is drifting away from seasons.
-----------------------------------------------------------------------------
Step 1: Add a leap day every 4 years
        ✔️ Fixes most of the problem
Step 2: Remove leap day every 100 years
        ❌ Because we added too many
        So: 1700 ❌, 1800 ❌, 1900 ❌
Step 3: Add it back every 400 years
        ✔️ Because now we removed too many again
        So: 1600 ✅, 2000 ✅
"""

year = int(input("Enter the year: "))

if (year%4 == 0 and year%100 != 0) or (year%400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")

"""
OP:
Enter the year: 1600
1600 is a leap year

OP:
Enter the year: 1900
1900 is not a leap year
"""