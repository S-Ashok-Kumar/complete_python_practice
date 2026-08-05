# Program to print numbers from 1 to N

# Step 1: Input target number N
N = int(input("Enter N: "))

# Step 2: Loop from 1 to N
# Note: range(1, N + 1) stops right before N + 1
for i in range(1, N + 1):
    print(i, end=" ")