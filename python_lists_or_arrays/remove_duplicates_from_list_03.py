"""
Problem: Remove Duplicates from List

Example 1:
Input:
[1, 2, 2, 3, 4, 4, 5]
Output:
[1, 2, 3, 4, 5]

Example 2:
Input:
[10, 20, 30, 20, 10, 40]
Output:
[10, 20, 30, 40]

Example 3:
Input:
[5, 5, 5, 5]
Output:
[5]

Example 4:
Input:
[7, 8, 9]
Output:
[7, 8, 9]

Example 5:
Input:
["apple", "banana", "apple", "orange", "banana"]
Output:
["apple", "banana", "orange"]

Example 6:
Input:
['a', 'b', 'a', 'c', 'b', 'd']
Output:
['a', 'b', 'c', 'd']

Example 7:
Input:
[100, 200, 100, 300, 200, 400, 500]
Output:
[100, 200, 300, 400, 500]

Example 8:
Input:
[1, 3, 2, 3, 4, 2, 5, 1]
Output:
[1, 3, 2, 4, 5]

Example 9:
Input:
[]
Output:
[]

Example 10:
Input:
[11, 22, 33, 22, 44, 11, 55, 33]
Output:
[11, 22, 33, 44, 55]
"""

numbers = [10, 20, 30, 20, 10, 40]
unique_numbers = []

for num in numbers:
    found = False

    for item in unique_numbers:
        if num == item:
            found = True
            break

    if found == False:
        unique_numbers.append(num)

print(unique_numbers)


"""
                OR
numbers = [10, 20, 30, 20, 10, 40]
empty_nums_list = []

for nums in numbers:
    if nums not in empty_nums_list:
        empty_nums_list.append(nums)
print(empty_nums_list)
"""