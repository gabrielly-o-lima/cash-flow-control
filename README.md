💰 Cash Flow Control
A terminal-based Python program for recording cash inflows and outflows, querying the transaction statement, and calculating the balance. Designed to practice programming logic: loops, conditionals, functions, lists, dictionaries, and input validation.

Features
Record transactions (inflow or outflow) with description and amount

View the statement containing all recorded transactions

Calculate the balance, with a message for negative, zero, or positive balance

Full validation of user input (the program does not crash on invalid data)

Accepts values in Brazilian numeric format (25,50 and 1.500,00) as well as 25.50

How to run
Prerequisite: Python 3 installed.

Clone the repository or download the file:
git clone https://github.com/gabrielly-o-lima/cash-flow-control.git
cd cash-flow-control

Run the program:
python cash_flow_control.py

Usage example
=== CASH CONTROL ===
1 - Record transaction
2 - View statement
3 - Calculate balance
0 - Exit
Choose an option: 1
Enter the transaction type (1 for inflow, 2 for outflow): 1
Enter the transaction description: Salary
Enter the amount (e.g., 25,50): 1500,00

=== CASH CONTROL ===
...
Choose an option: 1
Enter the transaction type (1 for inflow, 2 for outflow): 2
Enter the transaction description: Lunch
Enter the amount (e.g., 25,50): 25,50

=== CASH CONTROL ===
...
Choose an option: 2

=== TRANSACTION STATEMENT ===
Type: Inflow, Description: Salary, Amount: 1500.00
Type: Outflow, Description: Lunch, Amount: 25.50
===============================

=== CASH CONTROL ===
...
Choose an option: 3
Balance: 1474.50
Positive balance! Keep it up.

How the code works?
Each transaction is a dictionary, and all transactions are stored in a list:
transaction = {'type': 1, 'description': 'Salary', 'amount': 1500.00}

The program is divided into functions, each performing a single responsibility:

Function	Responsibility
read_amount()	Reads the entered amount, converts it, and validates it (repeats until valid)
register_transaction(transactions)	Prompts for type, description, and amount and appends the transaction to the list
show_statement(transactions)	Displays all recorded transactions (or warns that there are none)
calculate_balance(transactions)	Sums inflows (type 1), subtracts outflows (type 2), and returns the balance
The main menu is a while True loop that terminates only when the user selects option 0.

Validations
Field	Rejected input
Menu option	Any option that does not exist
Type	Letters and numbers other than 1 or 2
Description	Empty text or whitespace-only text
Amount	Letters, zero, negative numbers, inf, nan, and more than one comma
Known limitations
Data is not persisted. When the program is closed, the transactions are lost.

When the amount is entered without a comma, the dot is treated as a decimal separator. Therefore, 1.000 equals 1.0, not one thousand. For values with thousands separators, provide the cents with a comma: 1.000,00.

Next steps
□ Persist transactions to a file (.json or .csv)
□ Add categories to transactions (food, housing, leisure, etc.)
□ Display the total per category
□ Allow editing and deleting transactions
□ Store data in a database (MySQL)
Concepts practiced
while and for loops · if/elif/else conditionals · functions and return · lists and dictionaries · error handling with try/except · input validation · number formatting with f-strings

Author
Gabrielly Oliveira Lima
linkedin.com/in/gabrielly-oliveira-lima-bb6b5a391
