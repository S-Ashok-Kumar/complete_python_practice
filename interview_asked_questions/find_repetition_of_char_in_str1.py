text = "AAABBCDDDDAANNEEEHHHH"

count = 0
var = text[0]
for char in text:
    if var == char:
        count += 1
    else:
        print(var, count)
        var = char
        count = 1
print(var, count)

"""
OP:
A 3
B 2
C 1
D 4
A 2
N 2
E 3
H 4
"""