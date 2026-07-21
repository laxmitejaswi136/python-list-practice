# Pattern Printing using Nested Loops

# Square Pattern
print("Square Pattern")
size = int(input("Enter square size: "))

for i in range(size):
    for j in range(size):
        print("*", end=" ")
    print()

print()

# Right Triangle Pattern
print("Right Triangle Pattern")
height = int(input("Enter triangle height: "))

for i in range(1, height + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print()

# Pyramid Pattern
print("Pyramid Pattern")
height = int(input("Enter pyramid height: "))

for i in range(height):
    for j in range(height - i - 1):
        print(" ", end="")
    for k in range(2 * i + 1):
        print("*", end="")
    print()