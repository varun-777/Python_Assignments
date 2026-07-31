# 1. Imports
# No imports needed


# 2. Constants
# No constants needed


# 3. Functions
def calculator(a, b, operator):
    if operator == '+':
        print(a + b)

    elif operator == '-':
        print(a - b)

    elif operator == '*':
        print(a * b)

    elif operator == '/':
        if b == 0:
            print("Error: Cannot divide by zero")
        else:
            print(a / b)

    else:
        print(f"Unknown operator '{operator}'")


# 4. Main function
def main():
    calculator(10, 5, "+")   # 15
    calculator(10, 5, "-")   # 5
    calculator(10, 5, "*")   # 50
    calculator(10, 0, "/")   # Error: Cannot divide by zero
    calculator(10, 5, "%")   # Error: Unknown operator '%'


# 5. Main guard
if __name__ == "__main__":
    main()

# main() keeps the program's execution logic organized in one place and makes the code easier to read and maintain.
# It also allows the file to be imported as a module without automatically running the calculator examples.
