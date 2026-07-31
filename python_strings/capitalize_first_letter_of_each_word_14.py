"""
Capitalize first letter of each word
"""

sentence = "I opened my laptop to study and ended up watching reels for 2 hours"

word = ""
capitalize_word = ""
for i in sentence:
    if i == " ":
        if ord(word[0]) >= 97 and ord(word[0]) <= 122:
            word = chr(ord(word[0]) - 32)+word[1:] + " "
        # print(word[0])
        else:
            word = word + " "
        capitalize_word += word
        word = ""
    else:
        word += i
# print(capitalize_word)
if word != "":
    if ord(word[0]) >= 97 and ord(word[0]) <= 122:
        word = chr(ord(word[0]) - 32) + word[1:]
    capitalize_word += word
print(capitalize_word)


"""
OP:
I Opened My Laptop To Study And Ended Up Watching Reels For 2 Hours
"""