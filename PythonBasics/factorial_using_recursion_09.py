"""
Q. Find factorial using recursion:
In recursion, each function call must return a value, and that value must be used by the previous call.

Every recursive function must have a return statement.
That return can either:
return a value (for computation), or
return None (just to stop the recursion).
"""

def fact(n):
    if n == 0 or n == 1:
        return 1
    return n*fact(n-1)

num = int(input("Enter Number: "))
print(fact(num))

"""
OP:
Enter Number: 5
120
"""