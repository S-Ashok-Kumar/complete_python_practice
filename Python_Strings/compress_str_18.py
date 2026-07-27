"""
Compress string
Ex:
Input: aabccccaaa
Output: a2b1c4a3
"""

word = "aabccccaaa"

count = 0
compstr = ""
alphabet = word[0]
for ch in word:
    if ch == alphabet:
        count += 1
    else:
        compstr += alphabet + str(count)
        alphabet = ch
        count = 1

# add last character
compstr += alphabet + str(count)
print(compstr)

"""
OP:
a2b1c4a3
"""