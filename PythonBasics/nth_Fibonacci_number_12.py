"""
Q. Find nth Fibonacci number
"""

n = int(input("Enter n value: "))
a, b = 0, 1

if n == 0:
    print(0)
else:
    for i in range(2, n+1):
        a, b = b, a+b
    print(f"\nValue at nth {n} position is", b)

"""
OP:
Enter n value: 10

Value at nth 10 position is 55
"""