"""
Q. Print Fibonacci series up to N
0, 1, 1, 2, 3, 5, 8, 13.......
"""

n = int(input("Enter Number: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a+b

"""
OP1:
Enter Number: 10
0 1 1 2 3 5 8 13 21 34 
"""

"""
Q. Print Fibonacci series up to  using temp
0, 1, 1, 2, 3, 5, 8, 13.......
"""
print("\n------------------------------------------")

n = int(input("Enter Number: "))
c = 0
d = 1

for i in range(n):
    print(c, end=" ")
    temp = c
    c = d
    d = temp + c


"""
OP2:
Enter Number: 10
0 1 1 2 3 5 8 13 21 34 
"""