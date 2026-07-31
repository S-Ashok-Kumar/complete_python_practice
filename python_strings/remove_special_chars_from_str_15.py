"""
Remove special characters from string
"""
chars = "Hello@123!! Welcome#2026"

only_chars = ""
spl_chars = ""
for ch in chars:
    if (("A"<= ch <="Z") or
            ("a"<= ch <="z") or
            ("0"<= ch <="9")):
        only_chars += ch
    else:
        spl_chars += ch
print("Only alphabets: ",only_chars)
print("only spl_chars: ", spl_chars)

"""
OP:
Only alphabets:  Hello123Welcome2026
only spl_chars:  @!! #
"""