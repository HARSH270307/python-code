def add_menu():
    menu = {}
    item_count = int(input("Enter number of menu items: "))
    for _ in range(item_count):
        item = input("Enter item name: ")
        quantity = int(input(f"Enter available quantity for {item}: "))
        price = float(input(f"Enter price for {item}: "))
        menu[item] = {"qty": quantity, "price": price}
    return menu

def take_order(menu):
    ordered_menu = {}
    total_bill = 0
    order_count = int(input("\nEnter number of items to order: "))
    for _ in range(order_count):
        item = input("Enter item name to order: ")
        qty = int(input(f"Enter quantity for {item}: "))
        
        if item in menu:
            if menu[item]["qty"] >= qty:
                menu[item]["qty"] -= qty
                ordered_menu[item] = ordered_menu.get(item, 0) + qty
                cost = qty * menu[item]["price"]
                total_bill += cost
                print(f"{qty} x {item} ordered successfully. Subtotal: ₹{cost:.2f}")
            else:
                print(f"Only {menu[item]['qty']} {item}(s) left. Cannot process full order.")
        else:
            print(f"{item} is not on the menu.")
    return menu, ordered_menu, total_bill

def show_remaining(menu):
    print("\nRemaining Menu Items:")
    for item, details in menu.items():
        print(f"{item}: {details['qty']} available @ ₹{details['price']:.2f} each")

def show_ordered(ordered_menu):
    print("\nOrdered Menu Items:")
    if not ordered_menu:
        print("No items were ordered.")
    else:
        for item, qty in ordered_menu.items():
            print(f"{item}: {qty}")

menu = add_menu()
menu, ordered_menu, total_bill = take_order(menu)
show_remaining(menu)
show_ordered(ordered_menu)
print(f"\nTotal Bill: ₹{total_bill:.2f}")
