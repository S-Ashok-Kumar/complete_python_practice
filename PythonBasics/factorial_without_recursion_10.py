"""
Find factorial without recursion
"""

n = int(input("Enter Number: "))
fact = 1
for i in range(1, n+1):
    fact = fact * i
print(fact)

"""
OP:
Enter Number: 5
120
"""