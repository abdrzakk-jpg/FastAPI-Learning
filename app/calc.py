




def add(a, b):
    return a+b




class BankAccount:
    def __init__(self, starting_balance = 0):
        self.balance = starting_balance
        
        
    def deposit(self, amount: int):
        self.balance += amount
        
    def withdraw(self, amount: int):
        if amount > self.balance: # raise exception here
            raise Exception("Insuffecient Funds In Accuont !")
        self.balance -= amount
        
    def calc_intrests(self, ):
        self.balance = round(self.balance * 1.1)