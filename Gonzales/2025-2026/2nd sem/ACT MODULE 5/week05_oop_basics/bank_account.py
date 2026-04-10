class BankAccount_vldg:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.balance = balance
    
    def deposit_vldg(self, amount):
        self.balance += amount
        print("Deposit successful")
    
    def withdraw_vldg(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_vldg(self):
        print("Balance:", self.balance)

account_vldg = BankAccount_vldg("Juan", 5000)
account_vldg.deposit_vldg(1000)
account_vldg.withdraw_vldg(2000)
account_vldg.display_balance_vldg()
