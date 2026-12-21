menu = {
    1: ("Coffee", 20),
    2: ("Tea", 10),
    3: ("Sandwich", 50),
    4: ("Pizza", 100)
}

total = 0

while True:
    print("\n--- CANTEEN MENU ---")

    for key, value in menu.items():
        print(key, value[0], "Rs.", value[1])

    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 5:
        break

    if choice in menu:
        qty = int(input("Enter quantity: "))
        total += menu[choice][1] * qty
        print("Item Added Successfully")

    else:
        print("Invalid Choice")

print("Total Bill = Rs.", total)
print("Thank You!")
print("Thank You!")