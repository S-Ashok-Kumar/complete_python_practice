text = "AAABBCDDDDAANNEEEHHHH"

unique_string = ""
for char in text:
    if char not in unique_string:
        unique_string += char
print("unique_strings: ", unique_string)    # ABCDNEH

count = 0
for ch1 in unique_string:
    for ch2 in text:
        if ch1 == ch2:
            count += 1
    print(ch1,"-", count)
    count = 0

"""
OP:
unique_strings:  ABCDNEH
A - 5
B - 2
C - 1
D - 4
N - 2
E - 3
H - 4
"""


"""
text = "AAABBCDDDDAANNEEEHHHH"

unique_string = text[0]
first_index = text[0]
for char in text:
    if first_index == char:
        continue
    else:
        first_index = char
    unique_string += first_index
print("unique_strings: ", unique_string)    # ABCDNEH

count = 0
for ch1 in unique_string:
    for ch2 in text:
        if ch1 == ch2:
            count += 1
    print(ch1,"-", count)
    count = 0
"""


"""
OP:
unique_strings:  ABCDNEH
A - 5
B - 2
C - 1
D - 4
N - 2
E - 3
H - 4
"""