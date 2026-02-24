"""
-------------------------------------------------------
Simple ATM Machine
Author: Humza Bangash
Description:
A simple ATM program that allows the user to:
- Check Balance
- Deposit Money
- Withdraw Money
- Transfer Funds
- Exit the program

Uses:
- while loop
- match-case
- input validation
- formatted currency
-------------------------------------------------------
"""

# 1. Initialize balance
balance = 1000.00

# 2. Start main loop
while True:
    print("\n===== SIMPLE ATM =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Exit")

    choice = input("Select an option (1-5): ")

    match choice:

        # Case 1: Check Balance
        case "1":
            print(f"Your current balance is: ${balance:.2f}")

        # Case 2: Deposit
        case "2":
            amount = input("Enter deposit amount: ")

            if amount.replace('.', '', 1).isdigit():
                amount = float(amount)

                if amount > 0:
                    balance += amount
                    print(f"Deposit successful! New balance: ${balance:.2f}")
                else:
                    print("Deposit amount must be positive.")
            else:
                print("Invalid amount. Please enter a numeric value.")

        # Case 3: Withdraw
        case "3":
            amount = input("Enter withdrawal amount: ")

            if amount.replace('.', '', 1).isdigit():
                amount = float(amount)

                if amount <= 0:
                    print("Withdrawal amount must be positive.")
                elif amount > balance:
                    print("Insufficient funds. No overdrafts allowed.")
                else:
                    balance -= amount
                    print(f"Withdrawal successful! New balance: ${balance:.2f}")
            else:
                print("Invalid amount. Please enter a numeric value.")

        # Case 4: Transfer
        case "4":
            amount = input("Enter transfer amount: ")

            if amount.replace('.', '', 1).isdigit():
                amount = float(amount)

                if amount <= 0:
                    print("Transfer amount must be positive.")
                elif amount > balance:
                    print("Insufficient funds. Transfer cancelled.")
                else:
                    balance -= amount
                    print(f"Transfer successful! New balance: ${balance:.2f}")
            else:
                print("Invalid amount. Please enter a numeric value.")

        # Case 5: Exit
        case "5":
            print("Thank you for using the ATM. Goodbye!")
            break

        # Catch-all
        case _:
            print("Invalid selection. Please choose 1-5.")
