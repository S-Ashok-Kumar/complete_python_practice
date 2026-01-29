"""
    #
   ##
  ###
 ####
#####
"""

n = 5
for rows in range(n, 0, -1):
    for cols in range(n):
        if cols+1 < rows:
            print(" ", end="")
        else:
            print("#", end="")
    print()


# n = 5
# for i in range(n, 0, -1):   # 5-1=4     4-1=3       3-1=2   2-1=1   1-1=0
#     print(" "*(i-1) + "#"*(n-i+1))  # 5-5+1=1   5-4+1=2   5-3+1=3   5-2+1=4     5-1+1=5


"""
OP:
    #
   ##
  ###
 ####
#####
"""