"""
📝 Problem
Write a Python program that:
Takes the account balance as input.
Takes the withdrawal amount as input.

If the withdrawal amount is less than or equal to the balance, print:
Transaction Successful
Remaining Balance: <remaining_balance>

Otherwise, print:
Insufficient Balance

📌 Example 1
Input
Balance: 5000
Withdraw: 1200

Output
Transaction Successful
Remaining Balance: 3800

📌 Example 2
Input
Balance: 1500
Withdraw: 2000

Output
Insufficient Balance

📌 Example 3
Input
Balance: 500
Withdraw: 0 or -100

Output
Retry for 3 attempts.
Ask for "Enter valid withdraw amount:"
if attempts exceeds "Maximum attempts exceeded. Try after sometime"
"""
class ATM:
    # self.account_balance and self.withdraw_amount are instance variables.
    # They belong to each object and can be accessed from any method in the class using self.

    # account_balance and withdraw_amount are parameters of the __init__() method.
    # They receive values passed during object creation and exist only while the constructor is executing.

    def __init__(self, account_balance, withdraw_amount):
        self.account_balance = account_balance
        self.withdraw_amount = withdraw_amount

    def withdraw(self):

        # Checks whether the account balance is 0 or negative.
        if self.account_balance <= 0:
            print("Not enough money to withdraw")
            # return - immediately exits the method once an error is found.
            return

        # Retry condition: if the withdrawal amount is 0 or negative.
        # the program enters the loop and allows up to 3 retry attempts.
        elif self.withdraw_amount <= 0:
            for attempt in range(3):
                # If the withdrawal amount is positive integer,
                # exit the retry loop.
                if self.withdraw_amount > 0:
                    break

                print("*****Please enter valid withdraw amount*****")
                self.withdraw_amount = int(input("Enter valid withdraw amount: "))

            # If the user fails to enter a valid withdrawal amount
            # within 3 attempts, exit the method.
            if self.withdraw_amount <= 0:
                print("Maximum attempts exceeded. Try after sometime")
                return

        # Check whether the withdrawal amount exceeds the available account balance.
        if self.withdraw_amount > self.account_balance:
            print("Insufficient Balance")
            return

        # If all validations are passed,
        # perform the withdrawal and update the account balance.
        self.account_balance -= self.withdraw_amount
        print("Transaction Successful")
        print("Remaining Balance: ", self.account_balance)

# asking user inputs
account_balance = int(input("Enter account balance: "))
withdraw_amount = int(input("Enter withdraw amount: "))

# Creating object-atm of class-ATM
atm = ATM(account_balance, withdraw_amount)
# Calling the method-withdraw() using object-atm
atm.withdraw()

"""
OP: Example 1
Enter account balance: 5000
Enter withdraw amount: 1200
Transaction Successful
Remaining Balance:  3800

OP: Example 2
Enter account balance: 1500
Enter withdraw amount: 2000
Insufficient Balance

OP: Example 3
Enter account balance: 500
Enter withdraw amount: 0
*****Please enter valid withdraw amount*****
Enter valid withdraw amount: -100
*****Please enter valid withdraw amount*****
Enter valid withdraw amount: 300
Transaction Successful
Remaining Balance:  200
"""