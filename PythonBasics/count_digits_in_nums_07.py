"""
Count digits in a number
Two types:
    1. num = 876493
       count = 6

    2. num = 88874533377
       digit = 7
       digit_count = 3 (7 is repeated 3 times)
"""

# Type 1
num = 876493

count = 0
while num != 0:
    num = num//10
    count += 1
print("Length of nums: ",count)

"""
OP:
Length of nums:  6
Number of times a digit occur in nums:  4
"""



# ⚠ Edge case (important for interviews)
# If num = 0, this code prints 0, but mathematically 0 has 1 digit.
"""
num = 0
count = 0

if num == 0:
    count = 1
else:
    while num != 0:
        num = num // 10
        count += 1

print("count= ", count)

# OP:
# count=  1
"""

# Type 2
num = 88874345333777
digit = 3

count = 0
while num != 0:
    r = num%10
    if r == digit:
        count += 1
    num = num//10

print("Number of times a digit occur in nums: ",count)

"""
OP:
Number of times a digit occur in nums:  4
"""