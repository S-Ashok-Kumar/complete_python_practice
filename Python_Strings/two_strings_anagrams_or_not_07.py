"""
Write a program to check whether two given strings are anagrams of each other?
Anagrams means:
Two words use exactly the same letters, the same number of times, but in a different order.

Example 1
Input: "listen", "silent"
Output: Anagrams
------------------------
Example 2
Input: "rat", "car"
Output: Not Anagrams
"""

def create_dictionary(word):
    low_case_word = word.lower()

    dic = {}
    already_counted = ""
    for i in low_case_word:
        count = 0
        for j in low_case_word:
            if i == j:
                count += 1
        # print(i, count)

        found = False
        for k in range(len(already_counted)):
            if i == already_counted[k]:
                found = True
                break

        if not found:
            dic[i] = count
            already_counted += i
    return dic

word1 = "listen"
word2 = "silent"

var1 = create_dictionary(word1)
var2 = create_dictionary(word2)

if var1 == var2:
    print("Anagrams")
else:
    print("Not Anagrams")


"""
OP:
Anagrams
"""