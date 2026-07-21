num = 18

total = 0

for digit in str(num):
    total += int(digit)

if num % total == 0:
    print("Harshad Number")
else:
    print("Not Harshad Number")