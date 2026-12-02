class Bank:

    def __init__(self):

        self.accno = int(input("Enter Account Number: "))

        self.name = input("Enter Account Holder Name: ")

        self.acctype = input("Enter Account Type: ")

        self.balance = float(input("Enter Initial Balance: "))

 

    def deposit(self):

        amount = float(input("Enter Amount to Deposit: "))

        self.balance = self.balance + amount

        print("Amount Deposited Successfully")

 

    def withdraw(self):

        amount = float(input("Enter Amount to Withdraw: "))

        if amount <= self.balance:

            self.balance = self.balance - amount

            print("Amount Withdrawn Successfully")

        else:

            print("Insufficient Balance")

 

    def display(self):

        print("\n--- Account Details ---")

        print("Account Number:", self.accno)

        print("Name:", self.name)

        print("Account Type:", self.acctype)

        print("Balance:", self.balance)

 

 

# Main Program

b = Bank()

b.display()

 

b.deposit()

b.display()

 

b.withdraw()

b.display()

