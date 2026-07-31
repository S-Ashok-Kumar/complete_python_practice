"""
Remove duplicate characters
Input: banana
Output idea (after removing duplicates): ban
"""

# # Shortcut using inbuilt keywords
# l = "banana"
# words = l.lower()
#
# unique_chars = ""
# duplicate_chars = ""
# for char in words:
#     if char not in unique_chars:
#         unique_chars += char
#     else:
#         duplicate_chars += char
#
# print("Unique Chars: ", unique_chars)
# print("Duplicate chars: ", duplicate_chars)

# Pure Logic
l = "Oneoneplus"
words = l.lower()

unique_chars = ""
duplicate_chars = ""

for char in words:
    found = False

    # Manually check if char is already in unique_chars
    for c in unique_chars:
        if c == char:
            found = True
            break

    if found == False:
        unique_chars += char
    else:
        duplicate_chars += char

print("Unique Chars: ", unique_chars)
print("Duplicate chars: ", duplicate_chars)

"""
OP:
Unique Chars:  ban
Duplicate chars:  ana
"""