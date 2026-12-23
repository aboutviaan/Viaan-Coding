cart = []

def shop():
    while True:
        game = input("Game: ")
        price = float(input("Price: $"))
        amount = int(input("How many? "))

        cart.append([game, price, amount])

        if input("Adddd another? (y/n): ") == "n":
            break


def show():
    total = 0

    for game, price, amount in cart:
        cost = price * amount
        print(game, "x", amount, "$", cost)
        total += cost

    print("Total: $", total)


while True:
    print("===== GAME STORE =====")
    print("1. Buy Game")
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