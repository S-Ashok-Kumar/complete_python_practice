"""
Requirements
Create a class named: BankAccount

Instance Variables
account_holder
account_number
balance
Initialize them using the constructor.

Methods
1. deposit(amount)
Rules: Amount must be greater than 0.

Otherwise print:
Invalid Deposit Amount

If valid:
Deposit Successful
Current Balance: ₹xxxx

2. withdraw(amount)

Rules:
Amount must be greater than 0.
Balance should be sufficient.

Otherwise print:
Invalid Withdrawal Amount
or
Insufficient Balance

If successful:
Withdrawal Successful
Current Balance: ₹xxxx

3. check_balance()
Print:
Account Holder : Ashok
Account Number : 123456
Current Balance : ₹8500

Sample Flow
Enter Account Holder: Ashok
Enter Account Number: 12345
Enter Initial Balance: 5000
1. Deposit
2. Withdraw
3. Check Balance
4. Exit
The program should repeatedly show the menu until the user chooses Exit.

⭐ Bonus Challenge
Add these features:

Feature 1
Keep track of the number of transactions.
Example:
Total Transactions: 5

Feature 2
If the balance becomes less than ₹1000, print:
Low Balance Warning

Feature 3
Prevent the user from depositing or withdrawing decimal-negative values like:
-100
or
0
"""

class BankAccount:

    def __init__(self, acc_holder, acc_num, balance):
        self.acc_holder = acc_holder
        self.acc_num = acc_num
        self.current_balance = balance


    def deposit(self):
        amount = int(input("Enter Deposit Amount: "))
        if amount > 0:
            self.current_balance += amount
            print("Deposit Successful")
            print("Current Balance: ", self.current_balance)
        else:
            print("Invalid Deposit Amount")

    def withdraw(self):
        amount = int(input("Enter Withdrawal Amount: "))
        if amount <= 0:
            print("Invalid Withdrawal Amount")
        elif amount > self.current_balance:
            print("Insufficient Balance")
        else:
            self.current_balance -= amount
            print("Withdrawal Successful")
            print("Current Balance: ", self.current_balance)

    def check_balance(self):
        print("Account Holder: ", self.acc_holder)
        print("Account Number: ", self.acc_num)
        print("Current Balance: ", self.current_balance)

is_running  = True
while is_running :
    acc_holder = input("Enter Account Holder: ")
    acc_num = int(input("Enter Account Number: "))
    balance = int(input("Enter Initial Balance: "))
    while balance <= 0:
        balance = int(input("Enter Valid Initial Balance: "))

    obj = BankAccount(acc_holder, acc_num, balance)
    obj.deposit()
    obj.withdraw()
    obj.check_balance()

    end = input("Exit (YES/NO): ")
    if end.upper() == "YES":
        is_running  = False