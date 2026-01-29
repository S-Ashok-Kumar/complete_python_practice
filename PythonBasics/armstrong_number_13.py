"""
Q. Check if a number is Armstrong?
An Armstrong number is a number that is equal to the sum of its digits raised to the power of the total number of digits.

Some Armstrong Numbers:
                        153, 370, 371, 407
                        1634, 8208, 9474
                        54748, 92727, 93084
                        548834
"""

num = 548834
num_copy = num
original_num = num

length = 0
while num != 0:
    length += 1
    num = num//10
power = length
print(power)

armstng = 0
while num_copy != 0:
    r = num_copy%10
    armstng += r**power
    num_copy = num_copy//10
print(armstng)

if armstng == original_num:
    print(f"{armstng} is a Armstrong Number")
else:
    print(f"{armstng} is not a Armstrong Number")

"""
OP:
6
548834
548834 is a Armstrong Number
"""