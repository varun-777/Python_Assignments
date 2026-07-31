# 2.1 Swiggy Order Bill ⭐⭐
# Write place_order(customer, *items, **charges).

# place_order("Ravi", "Biryani", "Coke", "Gulab Jamun",
#             delivery=40, gst=25, discount=50)
# Output:
# Customer: Ravi
# Items ordered(3):
#   1. Biryani
#   2. Coke
#   3. Gulab Jamun
# Charges:
#   delivery: 40
#   gst: 25
#   discount: 50

# def place_order(customer, *items, **charges):
#     print(f"Customer: {customer}")
#     n = len(items)
#     print(f"Items ordered ({n})")
#     k = 1
#     for item in items:
#         print(f"{k}. {item}")
#         k += 1
#     print("Charges:")
#     for a, b in charges.items():
#         print(f"{a}: {b}")


# place_order("Ravi", "Biryani", "Coke", "Gulab Jamun",
#             delivery=40, gst=25, discount=50)

## ----------------------------------------------------------------##

# 2.2 Flexible Calculator ⭐
# calculator(a, b, op="+") supporting + - * / .

# calculator(10, 5) -> 15
# calculator(10, 5, "-") -> 5
# calculator(10, 5, "*") -> 50
# calculator(10, 0, "/") -> Error: cannot divide by zero
# calculator(10, 5, "%") -> Error: unknown operator '%'

def calculator(a, b, c):
    if c == '+':
        print(a+b)
    elif c == '-':
        print(a-b)
    elif c == '*':
        print(a*b)
    elif c == '/':
        if (b == 0):
            print("Error: Cannot divide by zero")
        else:
            print(a/b)
    else:
        print(f"Unknown operator '{c}'")

calculator(10, 5, "+")  # 15
calculator(10, 5, "-")  # 5
calculator(10, 5, "*")  # 50
calculator(10, 0, "/")  # Error: cannot divide by zero
calculator(10, 5, "%")  # Error: unknown operator '%'

## ----------------------------------------------------------------##

# 2.3 URL Query Builder ⭐⭐
# build_query(**filters) turns keyword arguments into a URL query string.

# build_query(city="hyderabad", rating=4, veg=True)
# -> city = hyderabad & rating = 4 & veg = True
# build_query()
# -> (empty string)
def build_query(**args):
    if len(args) == 0:
        print("empty string")
    else:
        parts = []
        for a, b in args.items():
            parts.append(f"{a}={b}")
        print(" & ".join(parts))


build_query(city="hyderabad", rating=4, veg=True)


## ----------------------------------------------------------------##

# 2.4 The Shopping Cart Bug 🔥 ⭐⭐
# This code is broken. Run it, observe the bug, explain why in a comment, then fix it.


def add_to_cart(item):
    cart = []
    cart.append(item)
    return cart


print(add_to_cart("pen"))
print(add_to_cart("book"))
print(add_to_cart("bag"))

# Buggy output:
# ['pen']
# ['pen', 'book']
# ['pen', 'book', 'bag']

# Expected output after your fix:
# ['pen']
# ['book']
# ['bag']
## ----------------------------------------------------------------##

# 2.5 Student Report Card ⭐⭐
# Accept a name, any number of marks, and optional details.
# report("Priya", 85, 92, 78, 90, section="A", year=2)
# Output:
# Student: Priya
# Section: A
# Year: 2
# Marks: 85, 92, 78, 90
# Total: 345
# Average: 86.25
# Result: PASS
# Pass mark = average >= 40.

def report(name,*marks,sec,yr):
    print(f"Student:  {name}")
    print(f"section:  {sec}")
    print(f"Student:  {name}")
    print(f"Student:  {name}")


report("Priya", 85, 92, 78, 90, section="A", year=2)
## ----------------------------------------------------------------##

# 2.6 Predict, Then Run 🔥 ⭐⭐⭐
# Write your prediction as a comment before running.


def mystery(a, b=[], *c, **d):
    b.append(a)
    return a, b, c, d


print(mystery(1))  # (1, [1], (), {})
print(mystery(2, [9])) #(2, [9, 2], (), {})
print(mystery(3))  # (3, [1, 3], (), {})  because default b = [] contains b = [1]
print(mystery(4, [7], 8, 9, x=10))  # (4, [7, 4], (8, 9), {'x': 10})
## ----------------------------------------------------------------##
