def add_menu():
    menu = {}
    item_count = int(input("Enter number of menu items: "))
    for _ in range(item_count):
        item = input("Enter item name: ")
        if item in menu:
            print(f"{item} already exists. Skipping.")
            continue
        quantity = int(input(f"Enter available quantity for {item}: "))
        price = float(input(f"Enter price for {item}: "))
        menu[item] = {"qty": quantity, "price": price}
    return menu

def take_order(menu, username):
    ordered_menu = {}
    total_bill = 0
    order_count = int(input(f"\n{username}, enter number of items to order: "))
    for _ in range(order_count):
        item = input("Enter item name to order: ")
        qty = int(input(f"Enter quantity for {item}: "))
        
        if item in menu:
            if qty <= 0:
                print("Quantity must be more than 0.")
                continue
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
    return ordered_menu, total_bill

def show_remaining(menu):
    print("\nRemaining Menu Items:")
    for item, details in menu.items():
        print(f"{item}: {details['qty']} available @ ₹{details['price']:.2f} each")

def show_user_orders(all_orders):
    print("\n=== All User Orders ===")
    for user, (ordered_menu, total) in all_orders.items():
        print(f"\nUser: {user}")
        if not ordered_menu:
            print("No items ordered.")
        else:
            for item, qty in ordered_menu.items():
                print(f"  {item}: {qty}")
            print(f"Total Bill: ₹{total:.2f}")


menu = add_menu()
user_count = int(input("\nEnter number of users: "))
all_orders = {}

for _ in range(user_count):
    username = input("\nEnter user name: ")
    ordered_menu, total_bill = take_order(menu, username)
    all_orders[username] = (ordered_menu, total_bill)

show_remaining(menu)
show_user_orders(all_orders)
