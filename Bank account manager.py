class BankAccount:
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def __str__(self):
        return f"{self.name} - Account: {self.account_number} - Balance: {self.balance}"

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be greater than 0")
            return
        if amount <= self.balance:
            self.balance -= amount
            
        else:
            print("Insufficient balance")

accounts = []

accounts.append(BankAccount("Yash", 798987, 100000))

def find_account(account_number):

    for account in accounts:

        if account.account_number == account_number:
            return account
    
    return None
def get_valid_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number
            else:
                print(f"Enter a number between {minimum} and {maximum}.")

        except ValueError:
            print("Please enter a number.")

def create_account():
    name = input("Enter your name: ")

    account_number = get_valid_number(
        "Enter your account number: ",
        100000,
        999999
    )

    if find_account(account_number):
        print("Account number already exists.")
        return

    balance = get_valid_number(
        "Enter your balance: ",
        0,
        100000
    )

    accounts.append(BankAccount(name, account_number, balance))

def view_accounts():
    if not accounts:
        print("No account found. Please add account first")
        return

    print("Account details: ")

    for i, account in enumerate(accounts, start=1):
        print("Account", i)
        print(account)
        print()

def deposit_money():
    account_number = get_valid_number(
        "Enter your account number: ",
        100000,
        999999
    )

    account = find_account(account_number)

    if not account:
        print("Account not found.")
        return

    amount = get_valid_number(
        "Enter amount to deposit: ",
        1,
        100000
    )

    account.deposit(amount)

def withdraw_money():
    account_number = get_valid_number(
        "Enter your account number: ",
        100000,
        999999
    )

    account = find_account(account_number)

    if not account:
        print("Account not found.")
        return

    amount = get_valid_number(
        "Enter amount to withdraw: ",
        1,
        100000
    )

    account.withdraw(amount)
def check_balance():
    account_number = get_valid_number(
        "Enter your account number: ",
        100000,
        999999
    )

    account = find_account(account_number)

    if not account:
        print("Account not found.")
        return
    
    print("Account holder:", account.name)
    print("Account number:", account.account_number)
    print("Current balance:", account.balance)

while True:
    print("""
===== Bank Management System =====
1. Create Account
2. View Accounts
3. Deposit
4. Withdraw
5. Check Balance
6. Exit
""")
    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()
        
    elif choice == "2":
        view_accounts()

    elif choice == "3":
        deposit_money()

    elif choice == "4":
        withdraw_money()

    elif choice == "5":
        check_balance()

    elif choice == "6":
        print("Exiting the program...")
        break

    else:
        print("Invalid choice. Please try again.")