# 1. Remove duplicate elements
n = [1, 2, 2, 3, 4, 4, 5]
print("1.Remove Duplicates:", list(set(n)))


# 2. Count the frequency of each element
n = [1, 2, 2, 3, 4, 4, 5]
freq = {}
for i in n:
    freq[i] = freq.get(i, 0) + 1
print("2.Frequency:", freq)


# 3. Find the most frequent element
max_key = max(freq, key=freq.get)
print("3.Most Frequent:", max_key)


# 4. Find the least frequent element
min_key = min(freq, key=freq.get)
print("4.Least Frequent:", min_key)


# 5. Check whether a given element exists
num = 3
if num in n:
    print("5.Element Exists")
else:
    print("5.Element Not Found")


# 6. Find the index without using index()
num = 4
for i in range(len(n)):
    if n[i] == num:
        print("6.Index:", i)
        break


# 7. Merge two lists
a = [1, 2, 3]
b = [4, 5, 6]
print("7.Merge:", a + b)


# 8. Find common elements
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
common = []
for i in a:
    if i in b:
        common.append(i)
print("8.Common:", common)


# 9. Elements in first list but not second
diff = []
for i in a:
    if i not in b:
        diff.append(i)
print("9.Difference:", diff)


# 10. Rotate left by one position
n = [10, 20, 30, 40, 50]
left = n[1:] + [n[0]]
print("10.Left Rotate:", left)


# 11. Rotate right by one position
right = [n[-1]] + n[:-1]
print("11.Right Rotate:", right)


# 12. Rotate by k positions
k = 2
rotate = n[k:] + n[:k]
print("12.Rotate by", k, ":", rotate)


# 13. Sort without using sort()
n = [5, 3, 1, 4, 2]
for i in range(len(n)):
    for j in range(i + 1, len(n)):
        if n[i] > n[j]:
            n[i], n[j] = n[j], n[i]
print("13.Sorted:", n)


# 14. Check whether list is sorted
flag = True
for i in range(len(n) - 1):
    if n[i] > n[i + 1]:
        flag = False
        break
print("14.Is Sorted:", flag)


# 15. Split list into two equal halves
n = [10, 20, 30, 40, 50, 60]
mid = len(n) // 2
print("15.First Half:", n[:mid])
print("15.Second Half:", n[mid:])