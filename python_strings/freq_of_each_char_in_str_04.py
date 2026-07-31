"""
Count frequency of each character in a sentence. Exclude spaces.
"""

words = "Hello World"
letter = words.lower()

already_counted = ""
for i in range(len(letter)):
    count = 0
    for j in range(len(letter)):
        if letter[i] == letter[j]:
            count += 1
    if letter[i] not in already_counted and letter[i] != " ":
        print(letter[i],"-", count)
        already_counted += letter[i]

"""
OP:
h - 1
e - 1
l - 3
o - 2
w - 1
r - 1
d - 1
"""


"""
# Using pure logic

let = "Bengaluru"
letter = let.lower()

already_counted = ""
for i in range(len(letter)):
    count = 0
    for j in range(len(letter)):
        if letter[i] == letter[j]:
            count += 1

    found = False
    for k in range(len(already_counted)):
        if letter[i] == already_counted[k]:
            found = True
            break

    if not found:
        print(letter[i], "-", count)
        already_counted += letter[i]
"""
