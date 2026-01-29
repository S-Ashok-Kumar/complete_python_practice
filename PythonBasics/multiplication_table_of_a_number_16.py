"""
Q. Print multiplication table of a number
"""

table = int(input("Enter which table want: "))

for i in range(1, 11):
    ans = table * i
    print(table, " * " , i, " = ", ans)

"""
OP:
Enter which table want: 10
10  *  1  =  10
10  *  2  =  20
10  *  3  =  30
10  *  4  =  40
10  *  5  =  50
10  *  6  =  60
10  *  7  =  70
10  *  8  =  80
10  *  9  =  90
10  *  10  =  100
"""