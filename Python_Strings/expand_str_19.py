"""
Expand compressed string (a3b2 → aaabb)
"""

word = "a2b1c4"

expstr = ""
for ch in range(0, len(word), 2):
    expstr += str(word[ch] * int(word[ch+1]))
print(expstr)

"""
OP:
aabcccc
"""