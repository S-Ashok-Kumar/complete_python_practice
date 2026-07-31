"""
Q. Print all prime numbers between 1 and N
A. [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
"""

num = int(input("Enter Number: "))      # 50
primes = []

for i in range(2, num+1):
    count = 0
    for j in range(1, i+1):
        if i%j == 0:
            count += 1
    # print(i, count)

    if count == 2:
        primes.append(i)
print(primes)


"""
OP:
Enter Number: 50
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
"""