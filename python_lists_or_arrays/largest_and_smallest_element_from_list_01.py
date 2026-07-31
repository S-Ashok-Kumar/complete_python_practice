"""
Example 1
Input:
[12, 45, 7, 89, 23, 5, 67]
Output:
Largest element : 89
Smallest element: 5

Example 2
Input:
[-10, -5, -30, -2, -15]
Output:
Largest element : -2
Smallest element: -30

Example 3
Input:
[100]
Output:
Largest element : 100
Smallest element: 100
"""

numbers = [12, 45, 7, 89, 23, 5, 67]
# numbers = [-10, -5, -30, -2, -15]
# numbers = [100]

largest = smallest = numbers[0]

for num in numbers[1:]:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print("Largest:", largest)
print("Smallest:", smallest)