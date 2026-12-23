cart = []

def order():
    while True:
        food = input("Candy: ")
        price = float(input("Price: $"))
        amount = int(input("Howww many? "))

        cart.append([food, price, amount])

        if input("Add more? (y/n): ") == "n":
            break

def show():
    total = 0

    for food, price, amount in cart:
        cost = price * amount
        print(food, "x", amount, "$", cost)
        total += cost

    print("Total: $", total)


while True:
    print("1. Order")
    print("2. View Order")
    print("3. Checkout")
    print("4. Quit")

    choice = input("Choose: ")

    if choice == "1":
        order()
    elif choice == "2":
        show()
    elif choice == "3":
        show()
        print("Thanks!")
        break
    elif choice == "4":
        break