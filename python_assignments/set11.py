# 11.1 Power Factory ⭐⭐
# square = make_power(2)
# cube = make_power(3)

# print(square(5))   # 25
# print(cube(3))     # 27
# print(make_power(4)(2))  # 16

def make_power(power):
    def calculate(number):
        return number ** power
    return calculate


square = make_power(2)
cube = make_power(3)

print(square(5))
print(cube(3))
print(make_power(4)(2))

# ==============================
# 11.2 Independent Counters ⭐⭐ 🔥
# c1 = make_counter()
# c2 = make_counter()

# print(c1(), c1(), c1())   # 1 2 3
# print(c2(), c2())         # 1 2
# print(c1())               # 4
# The two counters must not interfere. Use nonlocal .


def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


c1 = make_counter()
c2 = make_counter()

print(c1(), c1(), c1())
print(c2(), c2())
print(c1())

# ==============================
# 11.3 Running Average ⭐⭐⭐
# avg = make_averager()

# print(avg(10))    # 10.0
# print(avg(20))    # 15.0
# print(avg(30))    # 20.0
# print(avg(40))    # 25.0


def make_averager():
    total = 0
    count = 0

    def average(number):
        nonlocal total, count
        total += number
        count += 1
        return total / count

    return average


avg = make_averager()

print(avg(10))
print(avg(20))
print(avg(30))
print(avg(40))

# ==============================
# 11.4 Closure Stack ⭐⭐⭐
# Return push, pop, and size functions sharing one hidden list.

# push(10) -> Pushed 10. Size: 1
# push(20) -> Pushed 20. Size: 2
# push(30) -> Pushed 30. Size: 3
# pop() -> Popped 30. Size: 2
# pop() -> Popped 20. Size: 1
# size() -> 1
# pop() -> Popped 10. Size: 0
# pop() -> Stack is empty


def make_stack():
    stack = []

    def push(value):
        stack.append(value)
        return f"Pushed {value}. Size: {len(stack)}"

    def pop():
        if not stack:
            return "Stack is empty"
        value = stack.pop()
        return f"Popped {value}. Size: {len(stack)}"

    def size():
        return len(stack)

    return push, pop, size


push, pop, size = make_stack()

print("push(10)  -> ", push(10))
print("push(20)  -> ", push(20))
print("push(30)  -> ", push(30))
print("pop()     -> ", pop())
print("pop()     -> ", pop())
print("size()    -> ", size())
print("pop()     -> ", pop())
print("pop()     -> ", pop())

# ==============================
# 11.5 Call Me Once ⭐⭐⭐ 🔥
# once(func) lets a function actually run only the first time. After that it returns the cached result without re-running.

# @... ( or ) setup = once(expensive_setup)
# print(setup())   # Running setup...  ->  "DONE"
# print(setup())   # DONE   (no "Running setup..." printed)
# print(setup())   # DONE


def once(func):
    called = False
    result = None

    def wrapper():
        nonlocal called, result
        if not called:
            result = func()
            called = True
        return result
    return wrapper


@once
def setup():
    print("Running setup...")
    return "DONE"


print(setup())
print(setup())
print(setup())

# ==============================
# 11.6 UPI Wallet ⭐⭐⭐
# Closure-based wallet. The balance must be impossible to access from outside.

# create_wallet("Ravi", 1000)

# statement() -> Ravi's balance: 1000
# deposit(500)  ->  Deposited 500. Balance: 1500
# withdraw(2000)->  Insufficient funds. Balance: 1500
# withdraw(300) ->  Withdrew 300. Balance: 1200
# deposit(-100) ->  Deposit must be positive
# statement()   ->  Ravi's balance: 1200
# Then try to change the balance directly from outside. Write in a comment: can you?


def create_wallet(name, initial_balance):
    balance = initial_balance

    def deposit(amount):
        nonlocal balance
        if amount <= 0:
            return "Deposit must be positive"
        balance += amount
        return f"Deposited {amount}. Balance: {balance}"

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return f"Insufficient funds. Balance: {balance}"
        balance -= amount
        return f"Withdrew {amount}. Balance: {balance}"

    def statement():
        return f"{name}'s balance: {balance}"
    return deposit, withdraw, statement


deposit, withdraw, statement = create_wallet("Ravi", 1000)

print("statement()    ->", statement())
print("deposit(500)   ->", deposit(500))
print("withdraw(2000)->", withdraw(2000))
print("withdraw(300) ->", withdraw(300))
print("deposit(-100) ->", deposit(-100))
print("statement()    ->", statement())

# balance = 5000
# No, the wallet's balance cannot be changed directly from outside
# because balance is enclosed inside the create_wallet() closure.
