"""
#####
 ####
  ###
   ##
    #
"""

n = 5
for rows in range(n):
    for cols in range(n):
        if cols < rows:
            print(" ", end="")
        else:
            print("#", end="")
    print()


# n = 5
# for i in range(n):
#     print(" "*(i) + "#"*(n-i))
# # (n-i) - 5-0=5  5-1=4  5-2=3  5-3=2  5-4=1

"""
OP:
#####
 ####
  ###
   ##
    #
"""