# ATM SIMULATOR PROJECT
# Developed using Python

# Initial account details
correct_pin = "1234"
balance = 10000
transactions = []

# Function to check balance
def check_balance():
    print("\nYour current balance is: Rs.", balance)


# Function to deposit money
def deposit():
    global balance

    try:
        amount = float(input("\nEnter amount to deposit: Rs. "))

        if amount > 0:
            balance += amount
            transactions.append("Deposited: Rs. " + str(amount))
            print("Amount deposited successfully!")
            print("Updated balance: Rs.", balance)

        else:
            print("Please enter a valid amount.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


# Function to withdraw money
def withdraw():
    global balance

    try:
        amount = float(input("\nEnter amount to withdraw: Rs. "))

        if amount <= 0:
            print("Please enter a valid amount.")

        elif amount > balance:
            print("Insufficient balance!")

        else:
            balance -= amount
            transactions.append("Withdrawn: Rs. " + str(amount))
            print("Please collect your cash.")
            print("Remaining balance: Rs.", balance)

    except ValueError:
        print("Invalid input! Please enter numbers only.")


# Function to change PIN
def change_pin():
    global correct_pin

    old_pin = input("\nEnter your current PIN: ")

    if old_pin == correct_pin:
        new_pin = input("Enter your new 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            correct_pin = new_pin
            print("PIN changed successfully!")
        else:
            print("PIN must contain exactly 4 digits.")

    else:
        print("Incorrect current PIN!")


# Function to display mini statement
def mini_statement():
    print("\n------- MINI STATEMENT -------")

    if len(transactions) == 0:
        print("No transactions available.")

    else:
        for transaction in transactions:
            print(transaction)

    print("------------------------------")


# Main ATM program
print("================================")
print("       WELCOME TO PYTHON ATM")
print("================================")

# User login system
attempts = 3
logged_in = False

while attempts > 0:
    pin = input("\nEnter your 4-digit ATM PIN: ")

    if pin == correct_pin:
        print("\nLogin successful!")
        logged_in = True
        break

    else:
        attempts -= 1
        print("Incorrect PIN!")
        print("Attempts remaining:", attempts)

if logged_in:

    while True:

        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")
        print("==============================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            change_pin()

        elif choice == "5":
            mini_statement()

        elif choice == "6":
            print("\nThank you for using Python ATM!")
            print("Have a nice day!")
            break

        else:
            print("Invalid choice! Please select 1-6.")

else:
    print("\nYour account has been locked.")
    print("Please contact the bank.")

print("\nATM Session Ended.")