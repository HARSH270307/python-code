def is_valid_amount(value):
    return value.replace('.', '', 1).isdigit() and float(value) > 0

def main():
    transactions = []

    print("Enter your transactions (type 'done' when finished):")
    while True:
        t_type = input("Enter transaction type (credit/debit): ").strip().lower()
        if t_type == 'done':
            break
        if t_type not in ('credit', 'debit'):
            print("Invalid type. Please enter 'credit' or 'debit'.")
            continue

        amount_input = input("Enter amount: ").strip()
        if not is_valid_amount(amount_input):
            print("Invalid amount. Please enter a positive number.")
            continue

        amount = float(amount_input)
        transactions.append((t_type, amount))

    # Filter and print credit and debit transactions
    print("\n--- Transaction Summary ---")
    total_credit = 0
    total_debit = 0

    for t_type, amount in transactions:
        if t_type == 'credit':
            print(f"Credit: {amount:.2f}")
            total_credit += amount
        elif t_type == 'debit':
            print(f"Debit : {amount:.2f}")
            total_debit += amount

    total_balance = total_credit - total_debit

    print("\n--- Totals ---")
    print(f"Total Credit : {total_credit:.2f}")
    print(f"Total Debit  : {total_debit:.2f}")
    print(f"Total Balance: {total_balance:.2f}")

if _name_ == "_main_":
    main()
