"""
Q. Check if a number is prime
A. A prime number is a number greater than 1 that has exactly two factors:
   1 and itself
   [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
"""

num = int(input("Enter Number: "))  #45
if num <= 1:
    print(f"{num} is not a Prime Number")

else:
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not a Prime Number")
            break
    else:
        print(f"{num} is a Prime Number")


"""
OP:
Enter Number: 45
45 is not a Prime Number
"""