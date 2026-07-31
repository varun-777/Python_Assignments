# 1.1 Cricket Over Analyser
# You are given runs scored in each over of a T20 innings.

# Build an integer array and print the stats.

# Input:  [6, 12, 4, 0, 15, 8, 3, 20]

# Output:
# Total runs      : 68
# Highest over    : 20
# Lowest over     : 0
# Average per over: 8.5
# Maiden overs    : 1
# Bytes used      : 32

from array import array as arr
import sys
score_in_over = [6, 12, 4, 0, 15, 8, 3, 20]
print(f"Total runs       :{sum(score_in_over)}")
print(f"Highest over     :{max(score_in_over)}")
print(f"Lowest over      :{min(score_in_over)}")
print(f"Average per over :{sum(score_in_over)/len(score_in_over)}")
print(f"Maiden overs     :{score_in_over.count(0)}")
print(f"Bytes used       :{len(score_in_over)*4}")

## --------------------------------------------------------------------------------------##
# 1.2 Array Surgery ⭐⭐
# Start with array('i', [10, 20, 30, 40, 50]) and apply these operations in order. Print the array after each step.
# Operations:
#   1. append 60
#   2. insert 15 at index 1
#   3. remove the value 30
#   4. pop the element at index 0
#   5. reverse
# Output:
# After append: array('i', [10, 20, 30, 40, 50, 60])
# After insert: array('i', [10, 15, 20, 30, 40, 50, 60])
# After remove: array('i', [10, 15, 20, 40, 50, 60])
# After pop: array('i', [15, 20, 40, 50, 60])(popped 10)
# After reverse: array('i', [60, 50, 40, 20, 15])

a = arr('i', [10, 20, 30, 40, 50])
a.append(60)
print(f"After append: {a}")
a.insert(1, 15)
print(f"After insert: {a}")
a.remove(30)
print(f"After remove: {a}")
x = a.pop(0)
print(f"After pop: {a} (popped {x})")
a.reverse()
print(f"After reverse: {a}")

## --------------------------------------------------------------------------------------##

# 1.3 Second Highest Scorer ⭐⭐ 🔥
# Find the second largest element without using sort() or sorted().

# Input:  [45, 88, 12, 88, 67, 90]
# Output: Second largest = 88

# Input:  [5, 5, 5]
# Output: No second largest


def get_second_max(arr):
    ans = -(1e9+7)
    max1 = max(arr)
    for num in arr1:
        if num < max1:
            ans = max(ans, num)
    return ans


arr1 = [45, 88, 12, 88, 67, 90]
arr2 = [5, 5, 5]

res1 = get_second_max(arr1)
res2 = get_second_max(arr2)

print(f"Second largest = {res1}") if res1 != - \
    (1e9+7) else print("No second largest")
print(f"Second largest = {res2}") if res2 != - \
    (1e9+7) else print("No second largest")

## --------------------------------------------------------------------------------------##

# 1.4 Left Rotate by K ⭐⭐
# Rotate an array to the left by k positions.

# Input:  arr = [1, 2, 3, 4, 5, 6, 7],  k = 3
# Output: [4, 5, 6, 7, 1, 2, 3]

# Input:  arr = [1, 2, 3],  k = 5
# Output: [3, 1, 2]

a = list(map(int, input().split()))
k = int(input())
n = len(a)
k = k % n
a[0:k] = a[0:k][::-1]
a[k:n] = a[k:n][::-1]
a.reverse()
print(a)

## --------------------------------------------------------------------------------------##

# 1.5 Merge Two Sorted Arrays ⭐⭐⭐
# Merge two already-sorted arrays into one sorted array — without using sorted().

# Input:  a = [1, 4, 7, 9],  b = [2, 3, 8, 10, 15]
# Output: [1, 2, 3, 4, 7, 8, 9, 10, 15]


def merge_two(a1, a2):
    p1, p2 = 0, 0
    ans = []
    n1 = len(a1)
    n2 = len(a2)
    while (p1 < n1 and p2 < n2):
        if a1[p1] < a2[p2]:
            ans.append(a1[p1])
            p1 += 1
        else:
            ans.append(a2[p2])
            p2 += 1
    while (p1 < n1):
        ans.append(a1[p1])
        p1 += 1
    while (p2 < n2):
        ans.append(a2[p2])
        p2 += 1
    return ans


arr1 = list(map(int, input().split()))
arr2 = list(map(int, input().split()))

# print(merge_two(arr1, arr2))
## --------------------------------------------------------------------------------------##
