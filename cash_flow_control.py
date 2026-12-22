import math


# Reads and validates the entered amount, accepting comma or dot as the decimal separator
def read_amount():
    while True:
        amount_input = input('Enter the amount (e.g., 25,50): ').strip().replace(' ', '')

        if not amount_input:
            print("Invalid amount. Enter a number.")
            continue

        if amount_input.count(',') > 1:
            print("Invalid amount. Use only one comma for the cents.")
            continue

        if ',' in amount_input:
            # Brazilian format: dots are thousands separators, comma is the decimal separator
            normalized = amount_input.replace('.', '').replace(',', '.')
        else:
            # No comma: the dot (if present) is already the decimal separator
            normalized = amount_input

        try:
            amount = float(normalized)
        except ValueError:
            print("Enter numbers only.")
            continue

        if not math.isfinite(amount):
            print("Invalid amount. Please enter a finite number.")
        elif amount <= 0:
            print("Invalid amount. Please enter a positive number.")
        else:
            return amount


# Prompts for type, description, and amount and appends the transaction to the list
def register_transaction(transactions):
    # Type: repeats until 1 or 2 is entered
    while True:
        try:
            type = int(input('Enter the transaction type (1 for inflow, 2 for outflow): '))
            if type not in [1, 2]:
                print("Invalid type. Please enter 1 or 2.")
            else:
                break
        except ValueError:
            print('Enter a valid number for the transaction type.')

    # Description: repeats until non-empty
    while True:
        description = input('Enter the transaction description: ').strip()
        if not description:
            print("Invalid description. Please enter a description.")
        else:
            break

    # Amount: reading and validation are handled in read_amount()
    amount = read_amount()

    transaction = {'type': type, 'description': description, 'amount': amount}
    transactions.append(transaction)


# Displays all transactions (or warns that there are none)
def show_statement(transactions):
    print("\n=== TRANSACTION STATEMENT ===")
    if not transactions:
        print("No transactions recorded.")
        return

    for transaction in transactions:
        if transaction['type'] == 1:
            type_label = "Inflow"
        else:
            type_label = "Outflow"
        print(f"Type: {type_label}, Description: {transaction['description']}, Amount: {transaction['amount']:.2f}")

    print("===============================")


# Sums inflows (type 1), subtracts outflows (type 2), and returns the balance
def calculate_balance(transactions):
    balance = 0
    for transaction in transactions:
        if transaction['type'] == 1:
            balance += transaction['amount']
        elif transaction['type'] == 2:
            balance -= transaction['amount']
    return balance


# List that stores all transactions (each one is a dictionary)
transactions = []


# Main menu: repeats until the user selects 0
while True:
    print("\n=== CASH CONTROL ===")
    print("1 - Record transaction")
    print("2 - View statement")
    print("3 - Calculate balance")
    print("0 - Exit")

    option = input("Choose an option: ")

    if option == "1":
        register_transaction(transactions)
    elif option == "2":
        show_statement(transactions)
    elif option == "3":
        balance = calculate_balance(transactions)
        print(f"Balance: {balance:.2f}")
        if balance < 0:
            print("Negative balance! Watch your spending.")
        elif balance == 0:
            print("Zero balance!")
        else:
            print("Positive balance! Keep it up.")
    elif option == "0":
        print("See you later!")
        break
    else:
        print("Invalid option, please try again.")