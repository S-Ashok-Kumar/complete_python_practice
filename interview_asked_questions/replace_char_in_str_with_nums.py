# Question 1
# Approach-1
s = "ASHOK"
new = ""
for i in range(1, len(s)+1):
    # print(s[i-1])
    if i%2 == 0:
        new += s[i-1]
    else:
        new += str(i)
print(new)

"""
OP:
1S3O5
"""
            # OR
            
# Approach-2
s = "ASHOK"
new = ""
for i in range(len(s)):
    # print(s[i])
    if (i+1)%2 == 0:
        new += s[i]
    else:
        new += str(i+1)
print(new)

"""
OP:
1S3O5
"""

# Question 2
s = "ASHOK"
first_char = "3"
print(first_char+s[1:])

"""
OP:
3SHOK
"""