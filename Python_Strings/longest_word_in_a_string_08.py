"""
Find Longest word in a string
"Data structures and algorithms" → structures is the right answer.
(because "structures" occurs first)
"""

def convert_str_to_list(line):
    # Converting String into List
    words_list = []
    words = ""
    for i in line:
        if i == " ":
            words_list.append(words)
            words = ""
        else:
            words += i

    # To include the last word from string format to list format
    if words != "":
        words_list.append(words)
    return words_list

line = "blue is sky"
obj = convert_str_to_list(line)
print(obj)

# To find which is the longest word
high = len(obj[0])
longest_word = obj[0]
for k in obj:
    # print(k)
    if high < len(k):
        high = len(k)
        longest_word = k
print(longest_word)

"""
OP:
['blue', 'is', 'sky']
blue
"""