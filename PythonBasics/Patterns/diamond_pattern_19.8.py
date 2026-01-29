"""
  #
 ###
#####
 ###
  #
"""
n = 5
for rows in range(n):
    for cols in range(n):
        if rows > n//2: # bottom half
            if cols < rows-n//2 or cols > n - (rows - n // 2) - 1:
                print(" ", end="")
            else:
                print("#", end="")
        # top half + middle
        elif cols < n//2-rows or cols > n//2+rows:
            print(" ", end="")
        else:
            print("#", end="")
    print()
"""
OP:
  #  
 ### 
#####
 ### 
  #  
"""