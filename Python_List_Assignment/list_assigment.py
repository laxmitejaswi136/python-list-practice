# List Assignment

n = [10, 20, 10, 30, 40, 20, 50]

# 1. Remove duplicate elements
unique = []
for i in n:
    if i not in unique:
        unique.append(i)
print("Remove Duplicates:", unique)

# 2. Count frequency of each element
for i in unique:
    count = 0
    for j in n:
        if i == j:
            count += 1
    print(i, "=", count)

# 3. Most frequent element
max_count = 0
most = None
for i in unique:
    count = 0
    for j in n:
        if i == j:
            count += 1
    if count > max_count:
        max_count = count
        most = i
print("Most Frequent:", most)

# 4. Least frequent element
min_count = len(n)
least = None
for i in unique:
    count = 0
    for j in n:
        if i == j:
            count += 1
    if count < min_count:
        min_count = count
        least = i
print("Least Frequent:", least)

# 5. Check element exists
x = 30
if x in n:
    print(x, "Exists")
else:
    print(x, "Not Exists")

# 6. Find index without using index()
search = 40
for i in range(len(n)):
    if n[i] == search:
        print("Index of", search, "=", i)
        break

# 7. Merge two lists
list1 = [1,2,3]
list2 = [4,5,6]
merged = list1 + list2
print("Merged:", merged)

# 8. Common elements
a = [1,2,3,4]
b = [3,4,5,6]
common = []
for i in a:
    if i in b:
        common.append(i)
print("Common:", common)

# 9. Elements in first list not in second
diff = []
for i in a:
    if i not in b:
        diff.append(i)
print("Difference:", diff)

# 10. Left Rotate
lst = [1,2,3,4,5]
left = lst[1:] + lst[:1]
print("Left Rotate:", left)

# 11. Right Rotate
right = lst[-1:] + lst[:-1]
print("Right Rotate:", right)

# 12. Rotate by k positions
k = 2
rotate = lst[k:] + lst[:k]
print("Rotate by", k, ":", rotate)

# 13. Sort without sort()
arr = [5,2,4,1,3]
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i] > arr[j]:
            arr[i], arr[j] = arr[j], arr[i]
print("Sorted:", arr)

# 14. Check list is sorted
flag = True
for i in range(len(arr)-1):
    if arr[i] > arr[i+1]:
        flag = False
        break

if flag:
    print("List is Sorted")
else:
    print("List is Not Sorted")

# 15. Split into two equal halves
n = [10,20,30,40,50,60]
mid = len(n)//2
first_half = n[:mid]
second_half = n[mid:]
print("First Half:", first_half)
print("Second Half:", second_half)