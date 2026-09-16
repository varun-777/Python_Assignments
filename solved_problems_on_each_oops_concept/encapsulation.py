# Build a small Bank Account Management System using encapsulation:
# Create a BankAccount class with owner, account number and balance.
# Make balance a private variable using __balance.
# Create a deposit(amount) method that adds money only when
# the amount is greater than 0.
# Create a withdraw(amount) method that allows withdrawal only
# when the amount is greater than 0 and less than or equal to
# the current balance.
# Create a get_balance() method to return the current balance.
# Create a setter for balance that prevents the balance from
# being set to a negative value.
# Create two BankAccount objects with different owners and
# balances and perform deposit and withdrawal operations on them.
# Then try accessing __balance directly from outside the class
# and observe what happens.

class BankAccount():
    def __init__(self, owner, account_number, balance):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print('Deposit Failed!! Amount must be positive')

    def withdraw(self, amount):
        if 0 <= amount <= self.__balance:
            self.__balance -= amount
        else:
            print('Insufficient funds!! Check your balance..')

    def get_balance(self):
        return self.__balance


b1 = BankAccount("Varun", 1234567890, 100000)
b2 = BankAccount("Jayanth", 1987654321, 20000)

b1.deposit(2000)
b2.deposit(-100)
b1.withdraw(10000000)
b2.withdraw(1000)
print(b1.get_balance())
print(b2.get_balance())
try:
    print(b1.__balance)
except:
    print("You cannot access protected member outside the class")


# Then answer in comments:
#
# 1. Why is __balance made private?
# 2. What is the difference between _balance and __balance?
# 3. Why should we use deposit() and withdraw() instead of
#    directly modifying the balance?
# 4. What is the purpose of the getter and setter?
# 5. How does encapsulation prevent invalid data?
# 6. Is Python's private variable completely inaccessible?
#    Explain why.
# 7. What is the difference between encapsulation and abstraction?
