# Create a bank account holder simulator
import math
# Set flag variable to control the user logging activity
user_logging = False
correct_pin = 1234
tries = 3

# Create initial value menu
# create an empty list to store transaction history
current_balance = 0
CENTS_PER_DOLLAR = 100
transaction_history = []

print("Welcome to Village Bank!")

# Ensure user doesn't enter empty strings
while True:
    account_holder = input("Please, enter your name: ").strip()
    if account_holder != "":
        break

    print("Name cannot be empty.")
   
# Greet user
print(f"Hello {account_holder.title()}!")

# Ensure user enter correct pin
# Ensure account is locked after three tries
while tries > 0:
    try:
        pin_number = int(input("Enter your pin number: "))
    except ValueError:
        print("Invalid input! Numbers only.\n")
        continue  

    # only display menu when user enters correct pin
    if pin_number == correct_pin:
        print(f"Access Granted! {account_holder.title()}")
        print("\nHere are your account menu options:")
        user_logging = True
        break
    else: 
        tries -= 1
        if tries == 0:
            print("Too many incorrect attempts. Account Locked.\n")
            user_logging = False
        else:
            print(f"Incorrect! {tries} attempt{'s' if tries != 1 else ''} remaining")
                  
account_menu = {1:"Deposit", 2:"Withdraw", 3:"Check balance", 4:"View transaction history", 5:"Exit"}

while user_logging:
    # Only display menu when user enters the correct pin
    # Prompt user to choose their account menu options
    
    for key, value in account_menu.items():
        print(f"{key} = {value}")
    print()

    # Ensure users enter only number
    try:
        choice = int(input("Enter a number in the menu option (1, 2, 3, 4 or 5): ")) 
    except ValueError:
        print("Invalid input! Please enter a number only.\n")
        continue
    
    if choice not in account_menu:
        print("Invalid choice! Please enter a valid choice in the account menu options.\n")
        
    else:
        
        # Ensure users enter only numbers
        if choice == 1:

            while True:
                deposit = input("Please enter your deposit amount (enter 'c' to cancel): ").strip().lower()
                if deposit == "c":
                    break

                else:
                    try:
                        deposit = float(deposit)
                    except ValueError:
                        print("Invalid input! Numbers only.\n")
                        continue

                if not math.isfinite(deposit):
                    print("Please enter a valid dollar amount deposit, such as 19.87.\n")

                elif deposit <= 0:
                    print("Deposit amount must be greater than $0.\n")
                elif deposit != round(deposit, 2):
                    print("Please enter an amount in whole cents, such as 19.87.\n")
            
                else:
                    deposit_in_cents = round(deposit * CENTS_PER_DOLLAR)
                    current_balance += deposit_in_cents
                    balance_in_dollars = current_balance / CENTS_PER_DOLLAR

                    transaction_history.append(f"Deposit: ${deposit:.2f} | Balance: ${balance_in_dollars:.2f}")
                    print(f"Deposit: ${deposit:.2f} | Balance: ${balance_in_dollars:.2f}\n")

                    break
                                   
        elif choice == 2:

            # Return to the menu when there are no funds to withdraw.
            if current_balance == 0:
                print("You have insufficient funds!")
                continue

            while True:
                withdrawal = input("Please enter your withdrawal amount (enter 'c' to cancel): ").strip().lower()
                if withdrawal == "c":
                    break

                else:
                    try:
                        withdrawal = float(withdrawal)
                    except ValueError:
                        print("Invalid input! Numbers only.\n")
                        continue

                if not math.isfinite(withdrawal):
                    print("Please enter a valid dollar amount withdrawal, such as 19.87.\n")
            
                elif withdrawal <= 0:
                    print("Withdrawal amount must be greater than $0.\n")
                elif withdrawal != round(withdrawal, 2):
                    print("Please enter an amount in whole cents, such as 19.87.\n")
            
                else:
                    withdrawal_in_cents = round( withdrawal * CENTS_PER_DOLLAR)

                    if withdrawal_in_cents > current_balance:
                        print(f"Insufficient funds! -- Balance: ${current_balance / CENTS_PER_DOLLAR:.2f}\n")
                    else:
                        current_balance -= withdrawal_in_cents
                        balance_in_dollars = current_balance / CENTS_PER_DOLLAR
                        transaction_history.append(f"Withdraw: ${withdrawal:.2f} | Balance: ${balance_in_dollars:.2f}")
                        print(f"Withdraw: ${withdrawal:.2f} | Balance: ${balance_in_dollars:.2f}\n")

                        break
                                  
        elif choice == 3:
            print(f"Your current balance is ${current_balance / CENTS_PER_DOLLAR:.2f}\n")

        elif choice == 4:
            if len(transaction_history) == 0:
                print("No transaction history.\n")
            else:
                print("\nTransaction history:")
                for transaction in transaction_history:
                    print(transaction)
                print()
            
        elif choice == 5:
            print("Goodbye!\n")
            print(f"Your final balance is ${current_balance / CENTS_PER_DOLLAR:.2f}")
            print(f"You have made {len(transaction_history)} transactions.\n")
            user_logging = False

# Show the amount and type of transactions made
# Show final transactions history
if transaction_history:
    print("Final transaction history: ")
    for transaction in transaction_history:
        print(transaction)
        



