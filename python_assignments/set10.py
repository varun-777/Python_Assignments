# '''10.1 Map Warm-Ups ⭐
# Squares of [1,2,3,4,5]                  ->  [1, 4, 9, 16, 25]
# ["1","2","3","42"] to integers          ->  [1, 2, 3, 42]
# ["ravi","priya"] to uppercase           ->  ['RAVI', 'PRIYA']
# Lengths of ["hi","python","is"]         ->  [2, 6, 2]'''

from functools import reduce
numbers = [1, 2, 3, 4, 5]
print(
    f"Squares of [1,2,3,4,5]                  ->  {list(map(lambda x: x**2, numbers))}")

values = ["1", "2", "3", "42"]
print(f'["1","2","3","42"] to integers          ->  {list(map(int, values))}')

names = ["ravi", "priya"]
print(
    f'["ravi","priya"] to uppercase           ->  {list(map(str.upper, names))}')

words = ["hi", "python", "is"]
print(f'Lengths of ["hi","python","is"]         ->  {list(map(len, words))}')

# -----------------------------------------------------------------------------------------------------------//

# '''10.2 Temperature Converter ⭐
# Input:  [0, 25, 37, 100, -40]  (Celsius)
# Output: [32.0, 77.0, 98.6, 212.0, -40.0]  (Fahrenheit)
# Formula: F = C * 9/5 + 32. Notice -40 is the same in both scales.'''

celsius = [0, 25, 37, 100, -40]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))

print("Input: ", celsius, " (Celsius)")
print("Output:", fahrenheit, " (Fahrenheit)")

# ---------------------------------------------------------------------------------------------------------//
# '''10.3 Two Lists at Once ⭐⭐
# Use map with two iterables.

# names  = ["Ravi", "Priya", "Kiran"]
# marks  = [78, 92, 45]

# Output: ['Ravi: 78', 'Priya: 92', 'Kiran: 45']
# Then try it where the lists have different lengths and note what happens.'''

names = ["Ravi", "Priya", "Kiran"]
marks = [78, 92, 45]

result = list(map(lambda name, mark: f"{name}: {mark}", names, marks))
print("Output:", result)

names2 = ["Ravi", "Priya", "Kiran", "Anu"]
marks2 = [78, 92]

result2 = list(map(lambda name, mark: f"{name}: {mark}", names2, marks2))
print("Different lengths:", result2)

# ---------------------------------------------------------------------------------------------------------//

# '''10.4 Reduce Warm-Ups ⭐⭐
# Sum of [1,2,3,4,5]                 ->  15
# Product of [1,2,3,4,5]             ->  120
# Maximum of [3,7,2,9,4]             ->  9
# Join ["Python","is","powerful"]    ->  "Python is powerful"
# Longest word in ["hi","python","is"] -> "python"
# For each one, also write the built-in equivalent (sum, max, ...) in a comment.'''

nums = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, nums)
print("Sum of [1,2,3,4,5]                 ->", total)

product = reduce(lambda x, y: x * y, nums)
print("Product of [1,2,3,4,5]             ->", product)

nums2 = [3, 7, 2, 9, 4]
maximum = reduce(lambda x, y: x if x > y else y, nums2)
print("Maximum of [3,7,2,9,4]             ->", maximum)

words = ["Python", "is", "powerful"]
sentence = reduce(lambda x, y: x + " " + y, words)
print('Join ["Python","is","powerful"]     ->', f'"{sentence}"')

words2 = ["hi", "python", "is"]
longest = reduce(lambda x, y: x if len(x) > len(y) else y, words2)
print('Longest word in ["hi","python","is"] ->', f'"{longest}"')

# ---------------------------------------------------------------------------------------------------------------//

# '''10.5 Word Frequency Counter ⭐⭐⭐ 🔥
# Use reduce with a dictionary accumulator.

# Input:  ["apple", "banana", "apple", "cherry", "banana", "apple"]
# Output: {'apple': 3, 'banana': 2, 'cherry': 1}'''


words = ["apple", "banana", "apple", "cherry", "banana", "apple"]


def count_word(acc, word):
    acc[word] = acc.get(word, 0) + 1
    return acc


result = reduce(count_word, words, {})

print('Input: ', words)
print('Output:', result)

# -----------------------------------------------------------------------------------------------------------------//

# '''10.6 The Full Pipeline ⭐⭐⭐ 🔥
# Use filter → map → reduce together.

# sales = [
#     {"product": "Laptop",   "price": 55000, "qty": 3,  "region": "South"},
#     {"product": "Mouse",    "price": 500,   "qty": 20, "region": "North"},
#     {"product": "Monitor",  "price": 12000, "qty": 5,  "region": "South"},
#     {"product": "Keyboard", "price": 1500,  "qty": 12, "region": "South"},
#     {"product": "Printer",  "price": 8000,  "qty": 2,  "region": "North"},
# ]
# Output:
# Total South revenue: Rs 243,000
# Total North revenue: Rs 26,000
# Then rewrite the whole thing as one line using a generator expression and sum(). Which is more readable?'''


sales = [
    {"product": "Laptop", "price": 55000, "qty": 3, "region": "South"},
    {"product": "Mouse", "price": 500, "qty": 20, "region": "North"},
    {"product": "Monitor", "price": 12000, "qty": 5, "region": "South"},
    {"product": "Keyboard", "price": 1500, "qty": 12, "region": "South"},
    {"product": "Printer", "price": 8000, "qty": 2, "region": "North"},
]

south_sales = filter(lambda x: x["region"] == "South", sales)
south_revenue = map(lambda x: x["price"] * x["qty"], south_sales)
south_total = reduce(lambda x, y: x + y, south_revenue)

north_sales = filter(lambda x: x["region"] == "North", sales)
north_revenue = map(lambda x: x["price"] * x["qty"], north_sales)
north_total = reduce(lambda x, y: x + y, north_revenue)

print(f"Total South revenue: Rs {south_total:,}")
print(f"Total North revenue: Rs {north_total:,}")

south_one_line = sum(x["price"] * x["qty"]
                     for x in sales if x["region"] == "South")
north_one_line = sum(x["price"] * x["qty"]
                     for x in sales if x["region"] == "North")

print(f"Total South revenue: Rs {south_one_line:,}")
print(f"Total North revenue: Rs {north_one_line:,}")

# -------------------------------------------------------------------------------------------------------------------------------------//

# '''10.7 Sum of Squares of Evens ⭐⭐⭐
# Using only map, filter, and reduce — no loops, no comprehensions.

# Input:  1 to 10
# Output: 220        (4 + 16 + 36 + 64 + 100)

# Input:  1 to 100
# Output: 171700'''


def sum_of_squares(start, end):
    evens = filter(lambda x: x % 2 == 0, range(start, end + 1))
    squares = map(lambda x: x ** 2, evens)
    return reduce(lambda x, y: x + y, squares)


print("Input:  1 to 10")
print("Output:", sum_of_squares(1, 10))

print("\nInput:  1 to 100")
print("Output:", sum_of_squares(1, 100))

# -----------------------------------------------------------------------------------------------------------------------------------//
