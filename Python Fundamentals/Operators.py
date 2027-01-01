# Operators
# 01.Arithmetic Operators

a = 20
b = 3

print(a + b)   # Addition
print(a - b)   # Subtraction
print(a * b)   # Multiplication
print(a / b)   # Division
print(a // b)  # Floor Division
print(a % b)   # Modulus
print(a ** b)  # Power



# 02.Assignment Operators

x = 10

x += 5
print(x)  # 15

x -= 3
print(x)  # 12

x *= 2
print(x)  # 24

x /= 4
print(x)  # 6.0




# 03.Comparison Operators

a = 10
b = 5

print(a == b)  # False
print(a != b)  # True
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False



# 04.Logical Operators

age = 18

print(age >= 18 and age <= 25)  # True
print(age < 18 or age > 10)    # True
print(not(age >= 18))         # False



# 05.Identity Operators

a = [10, 20]
b = a
c = [10, 20]

print(a is b)      # True
print(a is c)      # False
print(a is not c)  # True



# 06.Membership Operators

languages = ["Python", "Java", "C++"]

print("Python" in languages)      # True
print("JavaScript" not in languages)  # True



# 07.Bitwise Operators

a = 5
b = 3

print(a & b)  # AND
print(a | b)  # OR
print(a ^ b)  # XOR
print(~a)     # NOT
print(a << 1) # Left Shift
print(a >> 1) # Right Shift



