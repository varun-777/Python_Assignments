# Build a small UPI payment system:

# A Payment parent class with pay(amount) that validates the amount and prints "Processing..."
# Three children — PhonePe, GooglePay, Paytm — each overriding pay() and calling super().pay(amount) first
# Overload __str__ on all four
# Overload __gt__ on a Transaction class so transactions can be compared by amount
# A process_all(payments, amount) function using duck typing — it must work even for a class that does not inherit from Payment
# Then answer in a comment: which of the three types of polymorphism did each part use, and why was that the right choice?


class Payment():
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    def pay(self, amount):
        if isinstance(amount, (int, float)) and amount > 0:
            print('Processing.....')
        else:
            raise TypeError(
                f'Amount should be int or float, got {type(amount)}')

    def __str__(self):
        return f"{self.name}    {self.amount}"


class PhonePe(Payment):
    def pay(self, amount):
        # Method overriding: pay() is already defined in Payment,
        # and PhonePe provides its own implementation by extending its behavior.
        super().pay(amount)
        print('Amount is paid through PhonePe')


class GooglePay(Payment):
    def pay(self, amount):
        # Method overriding: GooglePay provides its own implementation of pay().
        # super().pay(amount) first performs the common validation and processing.
        super().pay(amount)
        print('Amount is paid through GooglePay')


class Paytm(Payment):
    def pay(self, amount):
        # Method overriding: Paytm provides its own implementation of pay().
        super().pay(amount)
        print('Amount is paid through Paytm')


class netbanking():
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

    def pay(self, amount):
        if isinstance(amount, (int, float)) and amount > 0:
            print('Processing.....')
        else:
            raise TypeError(
                f'Amount should be int or float, got {type(amount)}')

        print('Amount is paid through netbanking')


class Transaction():
    def __init__(self, amount):
        self.amount = amount

    def __gt__(self, other):
        # Operator overloading: defines how the > operator should
        # behave when comparing two Transaction objects.
        return self.amount > other.amount


def process_all(payment_method):
    # Duck typing: we don't check the class or inheritance.
    # We only expect the object to have a pay() method and an amount attribute.
    return payment_method.pay(payment_method.amount)


methods = [
    PhonePe('varun', 500),
    GooglePay('aravind', 1000),
    Paytm('jayanth', 1500),
    netbanking('subbu', 2000)
]

for method in methods:
    # Duck typing allows this function to work with both Payment subclasses
    # and netbanking, even though netbanking does not inherit from Payment.
    process_all(method)


obj = Payment('Virat', 10000)
print(obj)


obj1 = Transaction(10000)
obj2 = Transaction(500)

# Operator overloading: obj1 > obj2 internally calls obj1.__gt__(obj2).
print(obj1 > obj2)
