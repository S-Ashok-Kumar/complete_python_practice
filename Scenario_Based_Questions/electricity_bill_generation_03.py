"""
📝 Problem
Write a Python program that calculates the electricity bill using the following rules:

Units Consumed	Rate per Unit
0–100	    ₹5
101–200	    ₹7
Above 200	₹10

Calculate the bill as:
If units are 100 or less:
bill = units × 5
If units are 101–200:
bill = units × 7
If units are above 200:
bill = units × 10

Print:
Total Bill: ₹<amount>

📌 Example 1
Input
80

Output
Total Bill: ₹400

📌 Example 2
Input
150

Output
Total Bill: ₹1050

📌 Example 3
Input
250

Output
Total Bill: ₹2500

🎯 Bonus Challenge
Handle these cases:
If units are 0, print:
No electricity consumed

If units are negative, print:
Invalid unit count
"""

class ElectricityBillGeneration:

    def __init__(self, units):
        self.units = units

    def generate_eb_bill(self):
        if self.units < 0:
            print("Invalid unit count")
        elif self.units == 0:
            print("No electricity consumed")
        else:
            if self.units <= 100:
                bill = self.units * 5
            elif self.units <= 200:
                bill = self.units * 7
            else:
                bill = self.units * 10

            print("Total Bill: ",bill)

units = int(input("Enter how many units used: "))
obj = ElectricityBillGeneration(units)
obj.generate_eb_bill()