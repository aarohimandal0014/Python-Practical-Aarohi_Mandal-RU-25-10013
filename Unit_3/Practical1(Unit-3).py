# Question 1 (Multi-Account Banking Application - Classes, Constructors, Encapsulation & Class Variables)
# Design a BankAccount class with private balance (__balance), protected account number, transaction history list, and class variables tracking total accounts and bank interest rate. Implement deposit(), withdraw() (with overdraft protection), transfer() between two account objects, @classmethod to update interest rate, and @staticmethod to validate account numbers. Build an interactive CLI menu to manage multiple accounts.

# Multi-Account Banking Application

class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 4.0

    # Constructor
    def __init__(self, name, account_number, balance):
        if not self.validate_account(account_number):
            raise ValueError("Invalid Account Number!")

        self.name = name
        self._account_number = account_number  # Protected
        self.__balance = balance  # Private
        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Static Method
    @staticmethod
    def validate_account(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Deposit
    def deposit(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")
        else:
            self.__balance += amount
            self.transaction_history.append(
                "Deposited: Rs." + str(amount)
            )
            print("Amount Deposited Successfully!")

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount!")

        elif amount > self.__balance:
            print("Insufficient Balance! Overdraft Not Allowed.")

        else:
            self.__balance -= amount
            self.transaction_history.append(
                "Withdrawn: Rs." + str(amount)
            )
            print("Amount Withdrawn Successfully!")

    # Transfer
    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Enter a valid amount!")

        elif amount > self.__balance:
            print("Insufficient Balance!")

        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                "Transferred: Rs." + str(amount)
            )

            receiver.transaction_history.append(
                "Received: Rs." + str(amount)
            )

            print("Transfer Successful!")

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest Rate Updated!")
        else:
            print("Invalid Interest Rate!")

    # Display Account
    def display(self):
        print("\nAccount Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance: Rs.", self.__balance)
        print("Interest Rate:", BankAccount.interest_rate, "%")

    # Transaction History
    def show_history(self):
        print("\nTransaction History:")
        if len(self.transaction_history) == 0:
            print("No Transactions Found!")
        else:
            for transaction in self.transaction_history:
                print(transaction)


# Main Program
accounts = {}

while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Account")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid Choice!")
        continue

    choice = int(choice)

    if choice == 1:
        name = input("Enter Account Holder Name: ")
        account_number = input("Enter 10 Digit Account Number: ")

        try:
            if account_number in accounts:
                print("Account Already Exists!")
                continue

            balance = float(input("Enter Initial Balance: "))

            if balance < 0:
                print("Balance Cannot Be Negative!")
                continue

            account = BankAccount(name, account_number, balance)
            accounts[account_number] = account

            print("Account Created Successfully!")

        except ValueError as e:
            print("Error:", e)

    elif choice == 2:
        number = input("Enter Account Number: ")

        if number in accounts:
            amount = float(input("Enter Deposit Amount: "))
            accounts[number].deposit(amount)
        else:
            print("Account Not Found!")

    elif choice == 3:
        number = input("Enter Account Number: ")

        if number in accounts:
            amount = float(input("Enter Withdrawal Amount: "))
            accounts[number].withdraw(amount)
        else:
            print("Account Not Found!")

    elif choice == 4:
        sender = input("Enter Sender Account Number: ")
        receiver = input("Enter Receiver Account Number: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter Transfer Amount: "))

            accounts[sender].transfer(
                accounts[receiver], amount
            )
        else:
            print("Account Not Found!")

    elif choice == 5:
        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].display()
        else:
            print("Account Not Found!")

    elif choice == 6:
        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].show_history()
        else:
            print("Account Not Found!")

    elif choice == 7:
        rate = float(input("Enter New Interest Rate: "))
        BankAccount.update_interest_rate(rate)

    elif choice == 8:
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == 9:
        print("Thank You for Using Banking Application!")
        break

    else:
        print("Invalid Choice!")

# OUTPUT

# ===== BANKING APPLICATION =====
# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Display Account
# 6. Transaction History
# 7. Update Interest Rate
# 8. Total Accounts
# 9. Exit
# Enter your choice: 1
# Enter Account Holder Name: Riya
# Enter 10 Digit Account Number: 1234567890
# Enter Initial Balance: 20000
# Account Created Successfully!

# ===== BANKING APPLICATION =====
# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Display Account
# 6. Transaction History
# 7. Update Interest Rate
# 8. Total Accounts
# 9. Exit
# Enter your choice: 2
# Enter Account Number: 1234567890
# Enter Deposit Amount: 10000
# Amount Deposited Successfully!

# ===== BANKING APPLICATION =====
# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Display Account
# 6. Transaction History
# 7. Update Interest Rate
# 8. Total Accounts
# 9. Exit
# Enter your choice: 6
# Enter Account Number: 1234567890

# Transaction History:
# Deposited: Rs.10000.0

# ===== BANKING APPLICATION =====
# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Display Account
# 6. Transaction History
# 7. Update Interest Rate
# 8. Total Accounts
# 9. Exit
# Enter your choice: 5
# Enter Account Number: 1234567890

# Account Holder: Riya
# Account Number: 1234567890
# Balance: Rs. 30000.0
# Interest Rate: 4.0 %

