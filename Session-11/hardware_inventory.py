#Task 1: hardware items

stock = {
    "Claw Hammer": 24,
    "Screwdriver": 45,
    "Drill Machine": 12,
    "Paint Brush": 30,
    "Nails": 60,
    "Needle Pliers": 20
}

print("Hardware Inventory:")
print("Item\t\tUnits")

for item, units in stock.items():
    print(item, "\t", units)



# TAsk 2: prices dictionary

prices = {
    "Claw Hammer": 150,
    "Screwdriver": 100,
    "Drill Machine": 1200,
    "Paint Brush": 80,
    "Nails": 5,
    "Needle Pliers": 200
}



# Q3 and Q4. Menu-driven inventory system

while True:

    print("\n----- HARDWARE SHOP MENU -----")
    print("1. Sale")
    print("2. Restock")
    print("3. Report")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # Sale option
    if choice == 1:

        item = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))

        if item in stock:

            if quantity <= stock[item] and quantity > 0:

                stock[item] = stock[item] - quantity

                bill = quantity * prices[item]

                print("Item:", item)
                print("Quantity:", quantity)
                print("Price per unit: Rs.", prices[item])
                print("Total Bill: Rs.", bill)
                print("Remaining Stock:", stock[item])

            else:
                print("Not enough stock")

        else:
            print("Not available")


    # Restock option
    elif choice == 2:

        item = input("Enter item name: ")
        units = int(input("Enter units to restock: "))

        if units > 0:

            if item in stock:

                stock[item] = stock[item] + units

            else:

                price = float(input("Enter price per unit: "))

                stock[item] = units
                prices[item] = price

            print("Updated Stock:", item, "-", stock[item], "units")

        else:
            print("Enter valid units")


    # Report option
    elif choice == 3:

        print("\n----- LOW STOCK ITEMS -----")

        for item, units in stock.items():

            if units < 10:
                print(item, "-", units, "units")

        print("\nTotal Units:", sum(stock.values()))

        print("\nAll Item Names:")
        print(*stock.keys(), sep=", ")


    # Exit option
    elif choice == 4:

        print("Thank you for visiting!")
        break

    else:

        print("Invalid choice")