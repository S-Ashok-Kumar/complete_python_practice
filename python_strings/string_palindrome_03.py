"""
Check if string is palindrome
"""

name = "MALAYALAM"
temp = name

rev_name = ""
lent = len(name)
for i in range(lent-1, -1, -1):
    rev_name += name[i]

print("Palindrome name is: ",rev_name)
if temp == rev_name:
    print("Palindrome")
else:
    print("Not a Palindrome")

"""
OP:
Palindrome name is:  MALAYALAM
Palindrome
"""