"""
Q. Print numbers from 1 to N without using loops
A. Since loops are not allowed, recursion is the natural alternative
   where a function calls itself until a base condition is met.


Note:
    * Recursion works using the call stack, which follows the LIFO (Last In First Out) principle.
    * When the base condition is reached, function calls start returning in reverse order —
      this process is known as "stack unwinding".

      prime_number(5)
        └── prime_number(4)
              └── prime_number(3)
                   └── prime_number(2)
                        └── prime_number(1)
                             └── prime_number(0)  ← base case
"""

def prime_number(n):
    if n == 0:
        return
    prime_number(n-1)
    print(n)

prime_number(5)

"""
Op:
1
2
3
4
5
"""