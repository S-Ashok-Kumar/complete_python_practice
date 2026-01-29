"""
Sum of digits of a number (Integer)

Use abs() method for negative cases
"""

num = 876493

sum = 0
while num != 0:
    r = num%10
    sum += r
    num = num//10
print("Sum of nums: ",sum)

"""
OP:
Sum of nums:  37
"""


"""
Sum of digits of a number (String)
"""
str_num = "876493"
print("Length of str_num: ",len(str_num))
sum = 0
for i in range(len(str_num)):
    sum += int(str_num[i])
print("Sum of nums:", sum)

"""
OP:
Length of str_num:  6
Sum of nums: 37
"""