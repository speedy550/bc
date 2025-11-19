# Global variable
from ATM import choice

balance = 0.0

# Function to show balance
def show_balance():
    print(f"Your balance is GHC {balance:.2f}")

# Function to deposit money
def deposit():
    global balance
    try:
       amount = float(input("Enter amount for deposit"))
       if amount < 0:
        print("Invalid deposit amount. Cannot be negative.")
       else:
        balance += amount
        print(f"GHC {amount:.2f} has been deposited to your account.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# Function to withdraw money
def withdraw():
    global balance
    try:
        amount = float(input("Enter amount to withdraw:"))
        if amount < 0:
            print("Invalid withdrawal amount. Cannot be negative.")
        elif amount > balance:
            print("Insufficient funds")
        else:
            balance -= amount
            print(f"GHC {amount:.2f} has been withdrawn from your account.")
    except ValueError:
            print("Invalid input. Please enter a number.")

# Main program
def main():
    while True:
        print("\nConsole Banking App")
        print("1. Show Balance")
        print("2. Deposit")
        print("3.Withdraw")
        print("4. Exit")
        choice = input("Select an option (1-4:)")
        if choice == "1":
            show_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using the console banking app. Goodbye!")
            break
        else:
            print("Invalid option. please try again.")

# Run the program
main()


