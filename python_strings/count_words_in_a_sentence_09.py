"""
Count words in a sentence
"""
sentence = "Learning   never exhausts the mind"

number_of_words = 0
words = ""
all_words = ""
for ch in sentence:
    if ch == " ":
        if words != "":
            all_words += words + "\n"
            number_of_words += 1
            words = ""
    else:
        words += ch

# add last word
if words != "":
    all_words += words + "\n"
    number_of_words += 1
# print(all_words + str(number_of_words) + "Words")
print(number_of_words, "Words")

"""
OP:
5Words
"""