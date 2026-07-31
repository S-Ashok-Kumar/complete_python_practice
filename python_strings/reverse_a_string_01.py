"""
Reverse a string
"""

name = "Ashok Kumar"
# print(name[::-1])
rev_name = ""
lent = len(name)
print(lent)
for i in range(lent-1, -1, -1):
    rev_name += name[i]

print(rev_name)

"""
OP:
11
ramuK kohsA
"""