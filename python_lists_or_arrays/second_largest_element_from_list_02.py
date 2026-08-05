"""
Find Second Largest Element

Example 1: Normal List
Input : [12, 45, 7, 89, 23, 5, 67]
Output:
Largest Element        : 89
Second Largest Element : 67

Example 2: Sorted List
Input : [10, 20, 30, 40, 50]
Output:
Largest Element        : 50
Second Largest Element : 40

Example 3: Negative Numbers
Input : [-10, -5, -30, -2, -15]
Output:
Largest Element        : -2
Second Largest Element : -5

Example 4: Duplicate Largest Elements
Input : [10, 20, 20, 30, 40, 40]
Output:
Largest Element        : 40
Second Largest Element : 30

Example 5: All Elements Same
Input : [5, 5, 5, 5]
Output:
Second Largest Element does not exist.

Example 6: Single Element
Input : [100]
Output:
Second Largest Element does not exist.

Example 7: Two Elements
Input : [15, 25]
Output:
Largest Element        : 25
Second Largest Element : 15

@Example 8: Two Equal Elements
Input : [20, 20]
Output:
Second Largest Element does not exist.

@Example 9: Largest at Beginning
Input : [90, 40, 60, 70, 80]
Output:
Largest Element        : 90
Second Largest Element : 80

Example 10: Largest at End
Input : [15, 25, 35, 45, 95]
Output:
Largest Element        : 95
Second Largest Element : 45
"""

# numbers = [12, 45, 7, 89, 23, 5, 67]
numbers = [15, 25, 35, 45, 95]

first_largest = numbers[0] # 12, 12, 45, 45, 89, 89, 89
second_largest = numbers[0] # 12, 12, 12, 12, 45, 45, 45

for num in numbers:
    if num > first_largest: # 12>12*, 45>12, 7>45*, 89>45, 23>89*, 5>89*, 67>89*
        second_largest = first_largest # 12, 45
        first_largest = num # 45, 89
    elif num > second_largest and num != first_largest: # 12>12&12!=99*, 7>12&7!=89*, 23>45&23!=89*, 5>45&5!=89*, 67>45&67!=89
        second_largest = num # 67

print("First Largest Number: ", first_largest)
print("Second Largest Number: ", second_largest)