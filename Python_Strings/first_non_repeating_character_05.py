"""
Find first non-repeating character

EX: swiss
s - repeated 3 times - not eligible
w - occurs 1 time    - eligible
i - occurs 1 time    - not eligible (because w occurs first i occurs second)

First non-repeating character = w
"""

words = "Texas A & M University Kingsville"
# To convert in lower case for consistency
word = words.lower()

non_repeated_letters = ""
# To iterate the complete string
for i in word:

    if i == " ":
        continue

    count = 0
    for j in word:
        if i == j:
            count += 1
    # print(i,count, end=" ")

    # Filters only non-repeating character
    if count == 1:
        non_repeated_letters += i

# Prints the first non-repeating character
if non_repeated_letters:
    print("Non-repeated chars:", non_repeated_letters)
    print("First non-repeating:", non_repeated_letters[0])
else:
    print("No non_repeated_letters found")


"""
OP:
Non-repeated chars: x&murykg
First non-repeating: x
"""