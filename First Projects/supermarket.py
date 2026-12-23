cart = []

def add_items():
    while True:
        item = input("What do you want to buy? ")
        price = float(input("Price: $"))
        quantity = int(input("How many???? "))

        cart.append([item, price, quantity])

        again = input("Addddd another item? (y/n): Hi how are you")
        if again == "n":
            break


def show_cart():
    total = 0

    for item in cart:
        name = item[0]
        price = item[1]
        quantity = item[2]

        print(name, "x" + str(quantity), "$" + str(price * quantity))

        total += price * quantity

    print("Total: $" + str(total))


while True:
    print(" SUPERMARKET ")
    print("1. Add items")
    print("2. View cart")
    print("3. Checkout")
    print("4. Quit")

    choice = input("Choose: ")

    if choice == "1":
        add_items()

    elif choice == "2":
        show_cart()

    elif choice == "3":
        show_cart()
        print("Thanks for shopping!")
        break

    elif choice == "4":
        break

    else:
        print("Invalid choice!")