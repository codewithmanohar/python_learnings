class ATM: 
    def __init__(self, amount, pin):
        self.__balance = amount
        self.pin = pin
    
    
    def check_balance(self, pin): 
        if self.pin == pin: 
            print(f"Account Balance : {self.__balance}")
        else: 
            print("Invalid pin")

    def deposit_money(self, amount, pin): 
        if self.pin == pin:
            self.__balance += amount
            print(f"Money Deposit Successful -> {amount}")
        else: 
            print("Invalid pin")
    
    def withdraw_money(self, amount, pin): 
        if self.pin == pin:
            if self.__balance > amount:     
                self.__balance -= amount
                print("Money Withdraw Successfull ")
            else: 
                print("Insufficient Balance")
        else: 
            print("Invalid Pin")

    

user = ATM(1000, "1231")


while True: 
    print("\n--- ATM Menu---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1": 
        pin = input("Enter the pin : ")
        user.check_balance(pin)
    elif choice == "2": 
        pin = input("Enter the pin : ")
        amount = input("Enter the amount : ")
        user.deposit_money(int(amount),pin)
    elif choice == "3":
        pin = input("Enter the pin : ")
        amount = input("Enter the amount : ")
        user.withdraw_money(int(amount), pin)
    elif choice == "4": 
        print("Thank you for using ATM!")
        break
    else: 
        print("Invalid choice!")

