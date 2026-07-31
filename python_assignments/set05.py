# # 5.1 Digit Sum ⭐
# # Input: 12345 -> Output: 15
# # Input: 9 -> Output: 9
# # Input: 100 -> Output: 1

def digit_sum(n, sum):
    if n == 0:
        return sum
    return digit_sum(n//10, sum+n % 10)


n = int(input())
print(digit_sum(n, 0))
# # -------------------------------------------------------------------------------------------#


# # 5.2 Reverse a String ⭐
# # Input: "DriveReady" -> Output: "ydaeRevirD"
# # Input: "a" -> Output: "a"
# # No slicing shortcut s[::-1]. Use recursion.

def reverse(s, p1, p2):
    if (p1 > p2):
        return s
    s[p1], s[p2] = s[p2], s[p1]
    return reverse(s, p1+1, p2-1)


s = input()
chars = list(s)
print("".join(reverse(chars, 0, len(s)-1)))

# # -------------------------------------------------------------------------------------------#

# 5.3 Palindrome Checker ⭐⭐
# Ignore spaces and case.

# Input: "madam" -> True
# Input: "Never odd or even" -> True
# Input: "python" -> False
# Input: "Was it a car or a cat I saw" -> True

def solve(text, p1, p2):
    if (p1 > p2):
        return True
    if (text[p1] != text[p2]):
        return False
    return solve(text, p1+1, p2-1)


def is_palindrome(text):
    text = text.replace(" ", "").lower()
    n = len(text)
    return solve(text, 0, n-1)


print(is_palindrome("madam"))
print(is_palindrome("Never odd or even"))
print(is_palindrome("python"))
print(is_palindrome("Was it a car or a cat I saw"))

# # -------------------------------------------------------------------------------------------#
# 5.4 Tower of Hanoi ⭐⭐⭐ 🔥
# Print every move and the total count.

# Input: 3 disks(A -> C using B)

# Output:
# Move disk 1: A -> C
# Move disk 2: A -> B
# Move disk 1: C -> B
# Move disk 3: A -> C
# Move disk 1: B -> A
# Move disk 2: B -> C
# Move disk 1: A -> C
# Total moves: 7
# For n disks the count should be 2 ^ n - 1. Verify with n = 4 (should be 15).

def hanoi(n, src, des, temp):
    if (n == 0):
        return
    hanoi(n-1, src, temp, des)
    print(f"Move disk {n}: {src} -> {des}")
    hanoi(n-1, temp, des, src)


src = 'A'
des = 'C'
temp = 'B'
n = 3
hanoi(n, src, des, temp)
print(f"Total moves: {2**n-1}")
n = 4
hanoi(n, src, des, temp)
print(f"Total moves: {2**n-1}")

# # -------------------------------------------------------------------------------------------#
# 5.5 Staircase Problem ⭐⭐⭐ 🔥
# You can climb 1 or 2 steps at a time. How many ways to reach step n?

# Input: 1  ->  1
# Input: 2  ->  2
# Input: 3  ->  3
# Input: 4  ->  5
# Input: 5  ->  8
# Input: 10 ->  89
# Notice the pattern. Then add @lru_cache and try n = 100.'''

from functools import lru_cache
@lru_cache(maxsize=None)

#  Using @lru_cache implements top-down dynamic programming automatically,
#  optimizing performance without hardcoding a fixed array size.

def cs(n):
    if n<2:
        return 1
    return cs(n-1)+cs(n-2)

print(cs(1))
print(cs(2))
print(cs(3))
print(cs(4))
print(cs(5))
print(cs(100))

# --------------------------------------------------------------------------------------------------//

# '''5.6 Flatten a Messy List ⭐⭐⭐
# Input:  [1, [2, 3, [4, [5, 6]], 7], 8]
# Output: [1, 2, 3, 4, 5, 6, 7, 8]

# Input:  [[[[1]]], 2, [[3, [4]]]]
# Output: [1, 2, 3, 4]'''

def flatten_list(messy_list):
    res=[]
    for item in messy_list:
        if isinstance(item,list):
            res.extend(flatten_list(item))
        else:
            res.append(item)
    return res

print(flatten_list([1, [2, 3, [4, [5, 6]], 7], 8]))
print(flatten_list([[[[1]]], 2, [[3, [4]]]]))

# -----------------------------------------------------------------------------------------//

# '''5.7 Recursive Binary Search ⭐⭐
# Input: [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], target = 23
# Output: Found at index 5

# Input: same list, target = 100
# Output: Not found (-1)'''

def bs(a,t,l,h):
    if l>h:
        return -1
    m=(l+h)//2
    if a[m]==t:
        return m
    if a[m]<t:
        return bs(a,t,m+1,h)
    else:
        return bs(a,t,l,m-1)

a=list(map(int,input().split(", ")))
a.sort()
t=int(input())
idx=bs(a,t,0,len(a)-1)
print(f"found at index {idx}" if idx!=-1 else "Not found")

# ---------------------------------------------------------------------------------------------//
