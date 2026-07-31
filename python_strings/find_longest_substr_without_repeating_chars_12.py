word = "applesapples"
empty_lis = []

for i in range(len(word)):
    empty_str = ""

    for j in range(i, len(word)):
        if word[j] not in empty_str:
            empty_str += word[j]
            # print(empty_str)
            empty_lis.append(empty_str)
        else:
            # print(empty_str + word[j], "- False")
            break

print(empty_lis)

longest_substr = empty_lis[0]

for j in range(len(empty_lis)):
    if len(longest_substr) < len(empty_lis[j]):
        longest_substr = empty_lis[j]

print("Longest Substring:", longest_substr)

"""
OP:
['a', 'ap', 'p', 'p', 'pl', 'ple', 'ples', 'plesa', 'l', 'le', 'les', 'lesa', 'lesap', 'e', 'es', 'esa', 'esap', 's', 'sa', 'sap', 'a', 'ap', 'p', 'p', 'pl', 'ple', 'ples', 'l', 'le', 'les', 'e', 'es', 's']
Longest Substring: plesa

"""