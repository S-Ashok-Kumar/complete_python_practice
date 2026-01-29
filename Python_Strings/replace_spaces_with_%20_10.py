"""
Replace spaces with %20

*Note:*
There are two ways space appears in URLs:
    In raw URL encoding             %20
    In form/query parameters        +

But in this question they asked to use %20
Wherever there is a space character " " in a string, you must replace it with the characters %20.

Why %20?
Because in URLs (web links), a space is not allowed. So browsers encode space as %20.

*EX:*
input: "Hello World"
output: "Hello%20World"
"""

sentence = "Hello World"

replaced_sentence = ""
for ch in sentence:
    if ch == " ":
        replaced_sentence += "%20"
    else:
        replaced_sentence +=ch

print(replaced_sentence)

"""
Hello%20World
"""