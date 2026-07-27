"""
"ABCD"	"CDAB"	True
"ABCD"	"DABC"	True
"ABCD"	"BCDA"	True
"ABCD"	"ABCD"	True
"ABCD"	"ACBD"	False
"""

# Check string rotation of another string.
str1 = "ABCD"
str2 = "BCDA"
full_str = str1+str1

if len(str1) != len(str2):
    print(False)
elif str2 in full_str:
    print(True)
else:
    print(False)

"""
OP:
True
"""

"""
# Generating rotations of string.
str1 = "ABCD"

for i in range(len(str1)):
    str2 = str1[(i+1):]+str1[:(i+1)]
    print(str2)

"""

"""
OP:
BCDA
CDAB
DABC
ABCD
"""
