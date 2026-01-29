"""
Reverse words in a sentence
"""

sentence = "Hello Guys! How are you?"

# Converting string to list
read_words = ""
words_list = []
for i in sentence:
    if i == " ":
        words_list.append(read_words)
        read_words = ""
    else:
        read_words += i

# after loop ends
if read_words != "":
    words_list.append(read_words)
print(words_list)

# Reversing a list and converting into string
reversed_string = ""
for l in range(len(words_list)-1, -1, -1):
    reversed_string += words_list[l]
    if l != 0:  # only add space when it's NOT the last word
        reversed_string += " "
print(reversed_string.strip())


"""
OP:
['Hello', 'Guys!', 'How', 'are', 'you?']
you? are How Guys! Hello
"""