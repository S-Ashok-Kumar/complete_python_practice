"""
Print a square star pattern of size n
"""

# Nested loop approach
n = 5
for rows in range(n):
   for cols in range(n):
       print(" * ", end="")
   print()


"""
OP:
*  *  *  *  *
*  *  *  *  *
*  *  *  *  *
*  *  *  *  *
*  *  *  *  *
"""


# # String multiplication approach
# n = 6
# for _ in range(n):
#    print(" * "*n)


"""
OP:
*  *  *  *  *  *
*  *  *  *  *  *
*  *  *  *  *  *
*  *  *  *  *  *
*  *  *  *  *  *
*  *  *  *  *  *
"""


# # Using List comprehension
# n = 7
# [print(" * "*n) for _ in range(n)]


"""
OP:
*  *  *  *  *  *  *
*  *  *  *  *  *  *
*  *  *  *  *  *  *
*  *  *  *  *  *  *
*  *  *  *  *  *  *
*  *  *  *  *  *  *
*  *  *  *  *  *  *
"""
