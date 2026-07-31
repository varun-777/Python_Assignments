# 3.1 Scope Puzzle Pack ⭐⭐ 🔥
# For each snippet: write your predicted output as a comment, run it, then write one line explaining what happened.
# Puzzle A

x = 10


def f():
    print(x)  # Error
    x = 20


f()

# # Puzzle B

x = 5


def f(x):
    x = 10
    print(x)


f(x)
print(x)  # 5

# # Puzzle C

x = "global"


def outer():
    x = "enclosing"

    def inner():
        print(x)  # enclosing
    inner()


outer()

# # # Puzzle D

if True:
    z = 99
print(z)  # 99

# -----------------------------------------------------------------------------------------#

# 3.2 Movie Ticket Counter ⭐⭐
# Use a global variable to track seats.

# Total seats: 100
# book(3) -> Booked 3 seats. Remaining: 97
# book(10) -> Booked 10 seats. Remaining: 87
# book(200) -> Only 87 seats left. Booking failed.
# cancel(5) -> Cancelled 5 seats. Remaining: 92
# status() -> 92 seats available out of 100

Total_seats = 100
total = 100


def book(seats):
    global Total_seats
    if (seats <= Total_seats):
        Total_seats -= seats
        print(f"Booked {seats} seats. Remaining: {Total_seats}")
    else:
        print(f"Only {Total_seats} seats left. Booking failed")


def cancel(seats):
    global Total_seats
    Total_seats += seats
    print(f"Cancelled {seats} seats. Remaining: {Total_seats}")


def status():
    print(f"{Total_seats} seats available out of {100}")


book(3)
book(10)
book(200)
cancel(5)
status()

# -----------------------------------------------------------------------------------------#


# 3.3 Same Counter, Two Ways ⭐⭐⭐
# Build a counter twice:

# Version A using global
# Version B using a nested function and nonlocal
# Then write 2-3 lines: which one is safer, and why?

# Version A: 1 2 3
# Version B: 1 2 3

# version A
count = 0


def inc():
    global count
    count += 1
    return count


print(inc())  # 1
print(inc())  # 2
print(inc())  # 3

# # version B


def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count
    return inner


counter = outer()
print(counter())
print(counter())
print(counter())

# -----------------------------------------------------------------------------------------#

# 3.4 LEGB in One File ⭐⭐
# Write a single program that demonstrates all four LEGB layers printing four different values.

# Expected output:
# Local: I am local
# Enclosing: I am enclosing
# Global: I am global
# Built-in: 5

x = "I am global"


def outer():
    y = "I am enclosing"

    def inner():
        x = "I am local"

        print("Local     :", x)
        print("Enclosing :", y)
        print("Global    :", globals()["x"])
        print("Built-in  :", len("hello"))

    inner()

outer()

# -----------------------------------------------------------------------------------------#
