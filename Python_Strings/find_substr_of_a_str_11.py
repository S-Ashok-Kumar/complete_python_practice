"""
Find all substrings of a string
"""
ch = "ABC"

count = 0
for i in range(len(ch)):
    char = ""
    for j in range(i, len(ch)):
        char += ch[j]
        count += 1
        print(char)

print("Total =",count,"substrings")

"""
OP:
A
AB
ABC
B
BC
C
Total = 6 substrings
"""