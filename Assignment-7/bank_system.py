from abc import ABC, abstractmethod

class Account(ABC):
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def display_info(self):
        pass

   
class BankAccount :
    bank_name = 'CIB'
    total_accounts = 0
    
    def __init__(self, account_number, owner_name, balance):
        
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance
        BankAccount.total_accounts += 1
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be a 10-digit string.")
        
    def display_info(self):
        return f"Bank Name: {BankAccount.bank_name} | Account Owner: {self.owner_name} | Balance: {self.balance} EGP "

    @classmethod
    def get_total_accounts(cls):
        return cls.total_accounts

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

    @staticmethod
    def validate_account_number(account_number) :
        return ( isinstance(account_number, str)  and len(account_number) == 10  and  account_number.isdigit() )

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)):
           raise ValueError("Balance should be only numeric.")
        if value < 0:
           raise ValueError("Balance cannot be negative.")
        self.__balance = value
        
    def deposit(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            print("unsuccessful transactions --> Amount must be a numeric value.")
            return -1
        if amount <= 0:
            print("unsuccessful transactions --> Amount must be greater than zero.")
            return -1
        self.balance += amount
        return f"successful transactions \n .New balance: {self.balance}."

    def withdraw(self, amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            print("unsuccessful transactions --> Amount must be a numeric value.")
            return -1
        if amount <= 0:
            print("unsuccessful transactions --> Amount must be greater than zero.")
            return -1
        if amount > self.balance:
            print("unsuccessful transactions --> Insufficient balance.")
            return -1
        self.balance -=  amount
        return f"successful transactions \n .New balance: {self.balance}."

acc1 = BankAccount("1234567890", "Ahmed Ali", 5000)
acc2 = BankAccount("2345678901", "Sara ashraf", 3000)
acc3 = BankAccount("3456789012", "Mona ahmed", 1500)
print(f"Account Owner: {acc1.owner_name}")
print(f"Account Number: {acc1.account_number}")
print(f"Current Balance: {acc1.balance} EGP")

try:
    acc_bad = BankAccount("4567890123", "ziad Tarek", -200)
except ValueError as e:
    print(f"negative balance: {e}")

    
try:
   acc4=BankAccount("12345", "farah adam", 1000)
except ValueError as e:
    print(f"invalid account number: {e}")

acc1.deposit(1000)
print(f"Current Balance: {acc1.balance} EGP")

acc2.deposit(-500)
print(f"Current Balance: {acc2.balance} EGP")

acc1.withdraw(1500)
print(f"Current Balance: {acc1.balance} EGP")

acc3.withdraw(10000)
print(f"Current Balance: {acc3.balance} EGP")


