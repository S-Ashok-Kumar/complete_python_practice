"""
Q. Reverse a number


Note:
    Both reversing and palindrome checking use the same reversal logic.
    Reversing → you just reverse and print/store it
    Palindrome → reverse and compare with original
"""

# Reversing an integer
num = 1234567
rev_num = 0
while num != 0:
    r = num%10
    rev_num = (rev_num*10) + r
    num = num//10

print(rev_num)


"""
OP:
7654321
"""