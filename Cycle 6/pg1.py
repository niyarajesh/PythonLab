class Bank:
    def assign(self):
        self.name = input("Enter depositor name: ")
        self.accno = input("Enter account number: ")
        self.type = input("Enter account type: ")
        self.balance = float(input("Enter initial balance: "))

    def deposit(self):
        amount = float(input("Enter amount to deposit: "))
        self.balance += amount
        print("Amount deposited successfully")

    def withdraw(self):
        amount = float(input("Enter amount to withdraw: "))

        if amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance")

    def display(self):
        print("\nAccount Details")
        print("Name:", self.name)
        print("Account Number:", self.accno)
        print("Account Type:", self.type)
        print("Balance:", self.balance)


b = Bank()
b.assign()
b.deposit()
b.withdraw()
b.display()
