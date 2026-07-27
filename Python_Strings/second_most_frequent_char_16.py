"""
Find second most frequent character
Ex:
Input:
s = "aaabbcdddde"
d → 4 ✅ (Most frequent), a → 3 ✅ (Second most frequent), b → 2, c → 1, e → 1
output: a

s = "mississippi"
m → 1, i → 4 ✅ (Most frequent), s → 4, p → 2 ✅ (Second most frequent)
"""
word = "mississippi"

# To find number of times a alphabet is repeated.
# And take them in two different lists letters, nums
already_counted = ""
letters = []
nums = []
for ch in word:
    count = 0
    for cr in word:
        if ch == cr:
            count += 1
    # print(ch, count)
    if ch not in already_counted:
        # already_counted += ch + str(count)
        already_counted += ch
        letters.append(ch)
        nums.append(count)
# print(already_counted)
print(letters, nums)


# Find the second-largest number from nums list
first_freq = 0
second_freq = 0
second_freq_char = ""
for i in range(len(nums)):
    if nums[i] > first_freq:
        second_freq = first_freq
        first_freq = nums[i]
    elif nums[i] > second_freq and nums[i] != first_freq:
            second_freq = nums[i]
# print("second most frequent Number is: ", second_freq)

#finding the alphabet/character which is equal to the second_freq
for j in range(len(nums)):
    if nums[j] == second_freq:
        second_freq_char = letters[j]
        break
# print("second most frequent character is: ", second_freq_char)

if second_freq == 0:
    print("No second most frequent character")
else:
    print("Second most frequent number:", second_freq)
    print("Second most frequent character:", second_freq_char)

"""
OP:
['m', 'i', 's', 'p'] [1, 4, 4, 2]
Second most frequent number: 2
Second most frequent character: p
"""