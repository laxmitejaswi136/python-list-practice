# 1. Print each number and its square
print("1. Number and Square")
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    print(num, "->", num ** 2)

print()

# 2. Print each character with its index
print("2. Character and Index")

def print_characters(text):
    for index, char in enumerate(text):
        print(index, ":", char)

print_characters("Python")

print()

# 3. Sum of even numbers
print("3. Sum of Even Numbers")
numbers = [10, 15, 20, 25, 30]
even_sum = 0

for num in numbers:
    if num % 2 == 0:
        even_sum += num

print("Sum of even numbers:", even_sum)

print()

# 4. Print dictionary key-value pairs
print("4. Dictionary Key-Value Pairs")
student = {
    "Name": "Tejaswi",
    "Age": 22,
    "Course": "Python"
}

for key, value in student.items():
    print(key, ":", value)

print()

# 5. Numbers divisible by 3 or 5
print("5. Numbers divisible by 3 or 5")

numbers = []

for i in range(1, 101):
    numbers.append(i)

for num in numbers:
    if num % 3 == 0 or num % 5 == 0:
        print(num)