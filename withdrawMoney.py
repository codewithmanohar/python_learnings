class Account: 
    def __init__(self, balance):
        self.balance = balance 

    def withdraw(self, amount):
        try: 
            if amount > self.balance: 
                raise Exception("Insufficient balance")
            self.balance -= amount
            print("Withdraw successful")
        except Exception as e : 
            print(e)

a = Account(1000)
a.withdraw(100)