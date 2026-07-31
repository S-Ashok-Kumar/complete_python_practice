"""
   *
  ***
 *****
*******
"""

n_rows = 4
n_cols = 7
for rows in range(n_rows):   #0,1,2,3
    for cols in range(n_cols):#0,1,2,3,4,5,6
        if cols < (n_cols//2-rows) or cols > (n_cols//2+rows):
            print(" ", end="")
        else:
            print("*", end="")
    print()

# (n_cols//2-rows) - 3-0=3 3-1=2   3-2=1   3-3=0
# (n_cols//2+rows) - 3+0=3 3+1=4   3+2=5   3+3=6

n_rows = 4
for i in range(n_rows):
    print(" " * (n_rows - i - 1) + "*" * (2 * i + 1))
