# Create a bank account holder simulator
import math

CENTS_PER_DOLLAR = 100


def get_valid_name():
    """Prompt for the account holder's name and return a nonempty string."""
    while True:
        account_holder = input("Please, enter your name: ").strip()
        if account_holder.replace(" ", "").isalpha():
            return account_holder

        print("Name cannot be empty or a digit.")


def verify_pin(tries, correct_pin_number):
    """Return True for a correct PIN or False when no attempts remain.

    Only incorrect numeric PINs count against the attempt limit.
    """
    while tries > 0:
        try:
            pin_number = int(input("Enter your pin number: "))
        except ValueError:
            print("Invalid input! Numbers only.\n")
            continue

        if pin_number == correct_pin_number:
            return True

        tries -= 1
        if tries == 0:
            print("Too many incorrect attempts. Account Locked.\n")
        else:
            print(f"Incorrect! {tries} attempt{'s' if tries != 1 else ''} remaining")

    return False


def get_valid_choice(account_menu):
    """Prompt for and return a valid number from the account menu."""
    while True:
        try:
            choice = int(
                input("Enter a number in the menu option (1, 2, 3, 4 or 5): ")
            )
        except ValueError:
            print("Invalid input! Please enter a number only.\n")
            continue

        if choice in account_menu:
            return choice

        print(
            "Invalid choice! Please enter a valid choice in the account menu options.\n"
        )


def get_valid_number(prompt):
    """Return a positive dollar amount as a float, or None if the user enters 'c'.

    Reject nonfinite amounts and fractions of a cent.
    """
    while True:
        valid_number = input(prompt).strip().lower()
        if valid_number == "c":
            return None

        try:
            valid_number = float(valid_number)
        except ValueError:
            print("Invalid input! Numbers only.\n")
            continue

        if not math.isfinite(valid_number):
            print("Please enter a valid dollar amount, such as 19.87.\n")
            continue

        if valid_number <= 0:
            print("Amount must be greater than $0.")
            continue

        if valid_number != round(valid_number, 2):
            print("Please enter an amount in whole cents, such as 19.87.\n")
            continue

        return valid_number


def convert_dollars_to_cents(amount):
    """Convert dollars to cents and round to the nearest integer."""
    amount = round(amount * CENTS_PER_DOLLAR)
    return amount


def apply_deposit(current_balance, deposit_in_cents):
    """Return the balance in cents after adding the deposit."""
    current_balance += deposit_in_cents
    return current_balance


def apply_withdrawal(current_balance, withdrawal_in_cents):
    """Return the balance in cents after subtracting the withdrawal."""
    current_balance -= withdrawal_in_cents
    return current_balance


def format_transaction(transaction_type, amount, balance_in_dollars):
    """Return a receipt showing the transaction type, amount, and new balance."""
    return f"{transaction_type.title()}: ${amount:.2f} | Balance: ${balance_in_dollars:.2f}"


def display_transaction_history(transaction_history):
    """Print each transaction in the order it was recorded."""
    for transaction in transaction_history:
        print(transaction)


def run_bank_account_simulator():
    """Run one session of the bank account simulator."""
    tries = 3
    correct_pin = 1234

    current_balance = 0
    transaction_history = []

    print("Welcome to Village Bank!")
    name = get_valid_name()
    # Greet user
    print(f"Hello {name.title()}!")

    user_logging = verify_pin(tries, correct_pin)
    # only display menu when user enters correct pin
    if user_logging:
        print(f"Access Granted! {name.title()}")
        print("\nHere are your account menu options:")

    account_menu = {
        1: "Deposit",
        2: "Withdraw",
        3: "Check balance",
        4: "View transaction history",
        5: "Exit"
    }

    while user_logging:
        # Only display menu when user enters the correct pin
        # Prompt user to choose their account menu options
        for key, value in account_menu.items():
            print(f"{key} = {value}")
        print()

        # Ensure users enter only numbers
        choice = get_valid_choice(account_menu)

        if choice == 1:
            deposit = get_valid_number(
                "Please enter your deposit amount (enter 'c' to cancel): "
            )
            if deposit is None:
                continue

            deposit_in_cents = convert_dollars_to_cents(deposit)
            current_balance = apply_deposit(current_balance, deposit_in_cents)
            balance_in_dollars = current_balance / CENTS_PER_DOLLAR

            formatted_transaction = format_transaction(
                "deposit", deposit, balance_in_dollars
            )
            transaction_history.append(formatted_transaction)
            print(formatted_transaction)

        elif choice == 2:
            # Return the menu when there are no funds to withdraw.
            if current_balance == 0:
                print("You have insufficient funds!")
                continue

            while True:
                withdrawal = get_valid_number(
                    "Please enter your withdrawal amount (enter 'c' to cancel): "
                )
                if withdrawal is None:
                    break

                withdrawal_in_cents = convert_dollars_to_cents(withdrawal)

                if withdrawal_in_cents > current_balance:
                    print(
                        f"Insufficient funds! -- Balance: ${current_balance / CENTS_PER_DOLLAR:.2f}\n"
                    )
                    continue

                current_balance = apply_withdrawal(current_balance, withdrawal_in_cents)
                balance_in_dollars = current_balance / CENTS_PER_DOLLAR

                formatted_transaction = format_transaction(
                    "withdrawal", withdrawal, balance_in_dollars
                )
                transaction_history.append(formatted_transaction)
                print(formatted_transaction)
                break

        elif choice == 3:
            print(
                f"Your current balance is ${current_balance / CENTS_PER_DOLLAR:.2f}\n"
            )

        elif choice == 4:
            if not transaction_history:
                print("No transaction history.\n")
            else:
                print("\nTransaction history:")
                display_transaction_history(transaction_history)
                print()

        elif choice == 5:
            print("Goodbye!\n")
            print(f"Your final balance is ${current_balance / CENTS_PER_DOLLAR:.2f}")
            print(
                f"You have made {len(transaction_history)} transaction{'s' if len(transaction_history) != 1 else ''}.\n"
            )
            user_logging = False

    # Show the amount and type of transactions made
    # Show final transactions history
    if transaction_history:
        print("Final transaction history: ")
        display_transaction_history(transaction_history)


run_bank_account_simulator()
