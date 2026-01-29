"""
Q. Check if a number is palindrome (integer, string)?

Note:
    Both reversing and palindrome checking use the same reversal logic.
    Reversing → you just reverse and print/store it
    Palindrome → reverse and compare with original
"""

# Example for integer
num = 1331
temp = num

rev_num = 0
while num != 0:
    r = num%10
    rev_num = (rev_num*10)+r
    num = num//10

print("Palindrome Number is: ", rev_num)
if temp == rev_num:
    print("Palindrome")
else:
    print("Not a Palindrome")

"""
OP:
Palindrome Number is:  1331
Palindrome
"""