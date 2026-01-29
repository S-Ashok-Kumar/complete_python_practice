"""
Q.Count vowels and consonants in a string
A:  * We should ask two questions for each character:
        1️⃣ Is it a letter?
        2️⃣ If yes → is it a vowel or a consonant?
    * Also we don't need to consider spaces

start = ord("A")
end = ord("Z")
print(start, end)       # 65 90

# print(chr(ord("A")+i), end=" ")
"""

s = "Bangalore has a lot of software companies"
text = s.lower()
print(text)
# print(len(text))

vowels_count = 0
consonant_count = 0
for i in range(len(text)):
    # print(text[i])
    if (text[i] == "a" or text[i] == "e" or text[i] == "i" or text[i] == "o" or text[i] == "u"):
        vowels_count += 1
    elif (text[i]>='a' and text[i]<='z'):
        # ((text[i]>='a' and text[i]<='z') or (text[i]>='A' and text[i]<='Z')) --> Use isalpha() instead of this line
        consonant_count += 1

print("vowels Count: ", vowels_count, " Consonant Count: ", consonant_count)