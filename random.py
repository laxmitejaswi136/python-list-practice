import random

# 1. Voting Eligibility
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

# 2. Grade Calculator
percentage = int(input("Enter your percentage: "))

if percentage >= 90:
    print("Grade A")
elif percentage >= 80:
    print("Grade B")
elif percentage >= 70:
    print("Grade C")
elif percentage >= 60:
    print("Grade D")
else:
    print("Grade F")

# 3. Simple Calculator
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    print("Result =", a + b)
elif operation == "-":
    print("Result =", a - b)
elif operation == "*":
    print("Result =", a * b)
elif operation == "/":
    print("Result =", a / b)
else:
    print("Invalid Operation")

# 4. Random Number Odd or Even
num = random.randint(1, 100)

print("Generated Number =", num)

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")