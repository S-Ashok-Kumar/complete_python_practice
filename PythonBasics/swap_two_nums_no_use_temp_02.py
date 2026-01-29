"""
Q. Swap two numbers without using a third variable
A. Python evaluates the right-hand side first, stores the values safely as a tuple,
   and then assigns them to the left-hand variables.

note:
    a = 10, b = 20
    a, b = b, a
    copy = (20, 10)
    a = copy[0] → 20, b = copy[1] → 10
    a = 20, b = 10
"""

a = input("Enter a value: ")    # 20
b = input("Enter b value: ")    # 10
print("Before Swapping: ", "a= ", a, "b= ", b)
a, b = b, a
print("After Swapping: ", "a= ", a, "b= ", b)

"""
OP:
Enter a value: 20
Enter b value: 10
Before Swapping:  a=  20 b=  10
After Swapping:  a=  10 b=  20
"""



"""
Swapping using temp
"""
a = 5
b = 4

temp = a
a=b
b = temp
print("a= ", a, "b= ", b)

"""
OP:
a=  4 b=  5
"""