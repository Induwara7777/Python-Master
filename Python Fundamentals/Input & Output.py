
# ==========================================
#          PYTHON INPUT AND OUTPUT
# ==========================================

# 01. Basic Output

print("Hello, World!")
print("Welcome to Python Programming")


# 02. Printing Variables

name = "Alex"
age = 20

print("Name:", name)
print("Age:", age)


# 03. Multiple Values

print("Python", "Java", "C++", sep=" | ")


# 04. End Parameter

print("Hello", end=" ")
print("World!")


# 05. User Input

username = input("Enter your username: ")

print("Welcome", username)


# 06. Integer Input

age = int(input("Enter your age: "))

print("Your age is:", age)


# 07. Float Input

price = float(input("Enter product price: "))

print("Product Price:", price)


# 08. Multiple Inputs

first_name = input("Enter first name: ")
last_name = input("Enter last name: ")

print("Full Name:", first_name, last_name)


# 09. F-Strings

student = input("Enter student name: ")
marks = int(input("Enter marks: "))

print(f"Student: {student}")
print(f"Marks: {marks}")


# 10. Simple Calculations with Input

number1 = float(input("Enter first number: "))
number2 = float(input("Enter second number: "))

total = number1 + number2

print("Total:", total)


# 11. Multiple Line Output

print("""
========================
    PYTHON PROGRAM
========================
Welcome to Python!
Learning Input & Output
========================
""")


# 12. Boolean Input

answer = input("Are you learning Python? (yes/no): ")

is_learning = answer.lower() == "yes"

print("Learning Python:", is_learning)


# ==========================================
#             PROGRAM COMPLETED
# ==========================================

print("Thank you for using this program!")
