matrix = [
    ["7", "35", "40", "34"],
    ["327", "47", "87", "85"],
    ["75", "42", "77", "57"],
    ["45", "50", "42", "87"]
]

# Count of 7's = 9
count = 0
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        each_char_num = matrix[i][j]
        # print(each_char_num)
        for k in range(len(each_char_num)):
            if each_char_num[k] == "7":
                count += 1
print("Count of 7's in a matrix= ", count)

"""
OP:
Count of 7's in a matrix=  9
"""