"""
*******
 *****
  ***
   *
"""
n_rows = 4
n_cols = 7
center = n_cols//2

for rows in range(n_rows): #0,1,2,3
    for cols in range(n_cols): #0,1,2,3,4,5,6       0>=1
        if cols < rows:
            print(" ", end="")
        elif cols < n_cols-rows: #7-0=7     7-1=6   7-2=5   7-3=4
            print("*", end="")
        else:
            print(" ", end="")
    print()


n = 4
for i in range(n):
    print(" "*i + "*"*(2*n-1-i*2))    #7  5   3   1

