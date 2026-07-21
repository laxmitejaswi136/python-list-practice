marks = [45, 78, 89, 66]

highest = marks[0]

for mark in marks:
    if mark > highest:
        highest = mark

print("Highest Marks:", highest)