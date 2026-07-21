# Python Loop Assignment

# Task 1: Countdown Timer
print("Task 1: Countdown Timer")
for i in range(10, 0, -1):
    print(i)
print("Boom!")

# Task 2: Lucky Numbers (Divisible by 7)
print("\nTask 2: Lucky Numbers")
for i in range(1, 101):
    if i % 7 == 0:
        print(i)

# Task 3: Game Score Total
print("\nTask 3: Game Score Total")
scores = [50, 65, 70]
total = 0

for score in scores:
    total += score

print("Total Score =", total)

# Task 4: Multiplication Table of 5
print("\nTask 4: Multiplication Table of 5")
for i in range(1, 11):
    print("5 x", i, "=", 5 * i)

# Task 5: Count Vowels in a String
print("\nTask 5: Count Vowels")

text = "Python Programming"
count = 0

for ch in text.lower():
    if ch in "aeiou":
        count += 1

print("Number of vowels =", count)