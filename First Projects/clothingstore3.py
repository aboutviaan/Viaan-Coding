cart = []

def shop():
    while True:
        item = input("Clothing item: ")
        price = float(input("Price: $"))
        amount = int(input("How many? "))

        cart.append([item, price, amount])

        if input("Add more? (y/n): ") == "n":
            break


def show():
    total = 0

    for item, price, amount in cart:
        cost = price * amount
        print(item, "x", amount, "$", cost)
        total += cost

    print("Total: $$$$", total)


while True:
    print("\n===== CLOTHING STORE =====")
    print("1. Shop")
    print("2. View Cart")
    print("3. Checkout")
    print("4. Quit")

    choice = input("Choose: ")

    if choice == "1":
        shop()

    elif choice == "2":
        show()

    elif choice == "3":
        show()
        print("Thanks for shopping!")
        break

    elif choice == "4":
        break

    else:
        print("Invalid choice!")