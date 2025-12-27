account = {"balance": 0}

while True:
    print("\n1.Credit  2.Debit  3.Balance  4.Exit")
    ch = input("Choose: ")

    if ch == "1":
        amt = int(input("Credit amount: "))
        account["balance"] += amt

    elif ch == "2":
        if account["balance"] == 0:
            print("Cannot debit. Balance is ₹0.")
        else:
            amt = int(input("Debit amount: "))
            if amt <= account["balance"]:
                account["balance"] -= amt
            else:
                print("Insufficient balance.")

    elif ch == "3":
        print(f"Balance: ₹{account['balance']}")

    elif ch == "4":
        break

    else:
        print("Invalid choice.")