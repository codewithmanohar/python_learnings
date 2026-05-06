class Bank:
    def __init__(self):
        self.balance = 1000     #private 

    def get_balance(self): 
        return self.balance

b = Bank()
print(b.get_balance())