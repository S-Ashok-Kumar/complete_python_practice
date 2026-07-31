"""
Check if string contains only digits

Input: "123456" → True
Input: "98a76"  → False
Input: "007"    → True
Input: "12 34"  → False
Input: ""       → False
"""

# ul = "09287373"
ul = "%#"
s = ul.lower()

nodigits = ""
digits = ""
for i in s:
    if i>="0" and i<="9":
        digits += i
    else:
        nodigits += i

if nodigits == "" and s != "":
    print(True)
else:
    print(False)


"""
OP:
# Ans: True     "If you use ul="09287373" or "123456" or "9876" - Output is True"
# Ans: False    "If you use ul="%#" or "12 34" or "98a76" - Output is False"
"""