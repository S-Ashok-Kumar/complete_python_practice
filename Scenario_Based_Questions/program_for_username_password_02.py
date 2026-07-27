"""
📝 Problem
Write a Python program that:
Takes a username as input.
Takes a password as input.
Use these valid credentials:
Username: admin
Password: python123

Print the following based on the conditions:
If both are correct:
Login Successful

If the username is incorrect:
Invalid Username

If the username is correct but the password is incorrect:
Invalid Password

📌 Example 1
Input
admin
python123

Output
Login Successful

📌 Example 2
Input
john
python123

Output
Invalid Username

📌 Example 3
Input
admin
hello123

Output
Invalid Password

🎯 Bonus Challenge (Highly Recommended)
Improve your program by handling these cases:

If the username is empty (""), print:
Username cannot be empty

If the password is empty (""), print:
Password cannot be empty
"""


def retry_feature(database_value, message):
    for _ in range(3):
        user_value = input(f"Please Enter Valid {message}: ")
        if user_value == database_value:
            return True
        print(f"Invalid {message}")

    print("***Maximum attempts reached, please try later***")
    return False

class VerifyLoginCredentials:

    valid_username = "admin"
    valid_password = "python123"

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def verify_details(self):
        if self.username == "":
            print("Username cannot be empty")

        elif self.password == "":
            print("Password cannot be empty")

        elif self.username != self.valid_username:
            retry_feature(self.valid_username, "Username")

        elif self.password != self.valid_password:
            retry_feature(self.valid_password, "Password")

        elif self.username == self.valid_username and self.password == self.valid_password:
            print("Login Successful")


uname = input("Enter UserName: ")
pword = input("Enter Password: ")
obj = VerifyLoginCredentials(uname, pword)
obj.verify_details()



