"""
Python Operators
Author: Your Name
Description: Demonstrates all types of Python operators with examples.
"""

print("=" * 50)
print("1. Arithmetic Operators")
print("=" * 50)

a = 10
b = 3

print("a =", a)
print("b =", b)
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)

print("\n" + "=" * 50)
print("2. Comparison Operators")
print("=" * 50)

x = 15
y = 20

print("x =", x)
print("y =", y)
print("x == y :", x == y)
print("x != y :", x != y)
print("x > y  :", x > y)
print("x < y  :", x < y)
print("x >= y :", x >= y)
print("x <= y :", x <= y)

print("\n" + "=" * 50)
print("3. Logical Operators")
print("=" * 50)

p = True
q = False

print("p and q :", p and q)
print("p or q  :", p or q)
print("not p   :", not p)

print("\n" + "=" * 50)
print("4. Assignment Operators")
print("=" * 50)

num = 10
print("Initial:", num)

num += 5
print("+= :", num)

num -= 2
print("-= :", num)

num *= 3
print("*= :", num)

num /= 2
print("/= :", num)

num //= 2
print("//= :", num)

num %= 4
print("%= :", num)

num **= 2
print("**= :", num)

print("\n" + "=" * 50)
print("5. Bitwise Operators")
print("=" * 50)

a = 5      # 0101
b = 3      # 0011

print("a & b :", a & b)
print("a | b :", a | b)
print("a ^ b :", a ^ b)
print("~a    :", ~a)
print("a << 1:", a << 1)
print("a >> 1:", a >> 1)

print("\n" + "=" * 50)
print("6. Membership Operators")
print("=" * 50)

numbers = [10, 20, 30, 40]

print("20 in numbers :", 20 in numbers)
print("50 in numbers :", 50 in numbers)
print("20 not in numbers :", 20 not in numbers)
print("50 not in numbers :", 50 not in numbers)

print("\n" + "=" * 50)
print("7. Identity Operators")
print("=" * 50)

list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("list1 is list2 :", list1 is list2)
print("list1 is list3 :", list1 is list3)
print("list1 == list3 :", list1 == list3)
print("list1 is not list3 :", list1 is not list3)