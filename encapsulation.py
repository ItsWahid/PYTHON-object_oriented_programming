# Object-oriented programming has four key principles that help you organize and manage code effectively. They are encapsulation, inheritance, polymorphism, and abstraction.

# Encapsulation is the bundling of the attributes and methods of an object into a single unit, the class.

# With encapsulation, you can hide the internal state of the object behind a simple set of public methods and attributes that act like doors. Behind those doors are private attributes and methods that control how the data changes and who can see it.

class Wallet:
    def __init__(self,balance):
        self.__balance = balance #For internal use by convention
    def __validate(self,amount):
        if amount < 0:
            raise ValueError("Amount must be positive number.")
    def deposit(self,amount):
        self.__validate(amount)
        self.__balance +=amount
    def withdraw(self,amount):
        self.__validate(amount)
        if amount > self.__balance:
            raise ValueError('Insufficient funds')
        self.__balance -= amount
    def get_balance(self):
        return self.__balance
acct_one = Wallet(100)
acct_one.deposit(50)
print(acct_one.get_balance())

acct_two = Wallet(450)
acct_two.withdraw(28)
print(acct_two.get_balance()) # 422


