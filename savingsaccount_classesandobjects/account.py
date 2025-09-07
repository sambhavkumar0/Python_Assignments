class SavingAccount:
    balance = 20000

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if username == self.username and password == self.password:
            return True
        else:
            print("Invalid Username or password")
            return False

    def withdraw(self, amount):
        if amount > SavingAccount.balance:
            return False
        SavingAccount.balance -= amount
        return True

# hard-coded credentials for object creation
sobj = SavingAccount('Admin', '123')

# user inputs
username = input("Enter user name: ")
password = input("Enter password: ")

if sobj.login(username, password):
    amount = int(input("Enter the amount to withdraw: "))
    if sobj.withdraw(amount):
        print(f"Balance amount after withdrawal is:  {SavingAccount.balance}")
    else:
        print("Insufficient funds to withdraw")
