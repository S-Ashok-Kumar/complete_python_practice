"""
Q. Find LCM of two numbers

Note:

finding LCM:

   2 | 24, 36, 72, 48
    ------------------
   2 | 12, 18, 36, 24
   -------------------
   3 | 6,  9,  18, 12
   -------------------
   3 |  2,  3,  6,  4
   -------------------
   2 |  2,  1,  2,  4
   -------------------
   2 |  1,  1,  1,  2
   -------------------
        1,  1,  1,  1

So, LCM = 2 * 2 * 3 * 3 * 2 * 2 = 144


other method to find LCM:
1️⃣ Find the highest number
Given numbers: 24, 36, 72, 48
Highest number: 72

2️⃣ Check if the highest number is divisible by all numbers
We check remainders using modulus (%), not division results.
72 % 24 = 0
72 % 36 = 0
72 % 72 = 0
72 % 48 = 24   ❌ (not 0)

Since 72 is not divisible by 48,
👉 72 is NOT the LCM

3️⃣ Move to the next multiple of the highest number
Now check multiples of 72:
72 × 1 = 72   ❌
72 × 2 = 144  ✅

Check divisibility:
144 % 24 = 0
144 % 36 = 0
144 % 72 = 0
144 % 48 = 0
All remainders are 0 ✅

4️⃣ Final Answer
LCM = 144
"""

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
a, b = 24, 36
max_num = max(a, b)

multiple = 1
while True:
    temp = max_num * multiple
    if temp % a == 0 and temp % b == 0:
        print(f"LCM of {a} and {b} is:", temp)
        break
    multiple += 1

print("---------------------------------------------------")


def lcm(p, q, r, s, max_num):
    multiple = 1
    while True:
        temp = max_num * multiple
        if temp % p == 0 and temp % q == 0 and temp % r == 0 and temp % s == 0:
            return temp
        multiple += 1


a, b, c, d = 24, 36, 72, 48
max_num = max(a, b, c, d)
result = lcm(a, b, c, d, max_num)
print(f"LCM of {a}, {b}, {c} and {d} is:", result)

"""
OP:
LCM of 24 and 36 is: 72
---------------------------------------------------
LCM of 24, 36, 72 and 48 is: 144
"""