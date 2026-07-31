"""
Q. Find GCD of two numbers


Note: Euclidean Algorithm
    * The Euclidean algorithm finds the HCF by repeatedly replacing the larger number
      with the remainder until the remainder becomes zero.

finding HCF:

   2 | 24, 36, 72, 48
    ------------------
   2 | 12, 18, 36, 24
   -------------------
   3 | 6,  9,  18, 12
   -------------------
       2,  3,  6,  4

So, the lsat line 2, 3, 6, 4 doesn't divide with the same number so, ignore that line.
Now HCF = 2 * 2 * 3 = 12

Other way to find HCF:
🔁 How the algorithm works (step-by-step logic)
1. Take two numbers a and b
2. Divide the larger number by the smaller number
3. Find the remainder r = a % b
4. Replace:
    a with b
    b with r
5. Repeat the process until the remainder becomes 0
6. The last non-zero divisor is the HCF
"""

# Simple way to find
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
# a, b = 24, 36
x, y = a, b

while y != 0:
    x, y = y, x % y
    """
    Instead of (x, y = y, x % y) you can use below lines of code.
    temp = y
    y = x%y
    x = temp
    """

print("HCF is:", x)

"""
OP:
Enter first number: 24
Enter second number: 36
HCF is: 12
"""

print("----------------------------------------------------------------------")

# If you want to find the HCF between more than two numbers. for example four numbers.
a, b, c, d = 24, 36, 72, 48

def hcf(x, y):
    while y != 0:
        temp = y
        y = x%y
        x = temp
    return x

result = hcf(a,b)
result = hcf(result,c)
result = hcf(result, d)

print("H.C.F is: ", result)

"""
OP:
----------------------------------------------------------------------
H.C.F is:  12
"""