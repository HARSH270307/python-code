menu = {
    "burger": [80, 20],
    "pizza": [150, 10],
    "pasta": [120, 15],
    "fries": [60, 25],
    "coke": [40, 30]
}

balance = 0

while True:
    option = input("\n1.Menu 2.Search 3.Buy 4.Balance 5.Exit\nOption: ")

    if option == "1":
        for item in menu:
            print(f"{item} {menu[item][0]} stk:{menu[item][1]}")

    elif option == "2":
        name = input("Item: ")
        print(f"{name} {menu[name][0]} stk:{menu[name][1]}" if name in menu else "Not found")


    elif option == "3":
        name = input("Buy: ")
        if name in menu:
            qty = int(input("Qty: "))
            if qty > 0 and menu[name][1] >= qty:
                total = qty * menu[name][0]
                menu[name][1] -= qty
                balance += total
                print(f"{name} x{qty} = {total}")
            else: print("No stock or invalid qty")
        else: print("Not found")


    elif option == "4": print(f"Total {balance}")
    elif option == "5": break
