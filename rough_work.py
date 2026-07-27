word = "applesapples"
empty_str = ""
empty_lis = []
for i in word:
    if i not in empty_str:
        empty_str += i
        # print(empty_str)
        empty_lis.append(empty_str)
    else:
        empty_str = i
        # print(empty_str)
        empty_lis.append(empty_str)

print(empty_lis)

longest_substr = empty_lis[1]
for j in range(len(empty_lis)):
    if len(longest_substr) < len(empty_lis[j]) :
        longest_substr = empty_lis[j]

print(longest_substr)