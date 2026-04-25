# my personal app which calculate my finance
expenselist = []

name = input("Enter your name: ")
print("Welcome to my app", name)

while True:
    print("\n=== MENU ===")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Charges")
    print("4. Exit App")

    choice = int(input("Enter your choice: "))

    # ADD EXPENSE
    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter category (Food, Makeup, Cloth, Other): ")
        description = input("Enter description: ")
        amount = float(input("Enter amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenselist.append(expense)
        print(" Expense added!")

    # VIEW ALL
    elif choice == 2:
        if len(expenselist) == 0:
            print(" No expenses added")
        else:
            print("\n=== Your Expenses ===")
            count = 1
            for ele in expenselist:
                print(f"{count}. {ele['date']} | {ele['category']} | {ele['description']} | {ele['amount']}")
                count += 1

    # TOTAL
    elif choice == 3:
        total = 0
        for ele in expenselist:
            total += ele["amount"]

        print(" Total Expenses:", total)

    # EXIT
    elif choice == 4:
        print("Thanks dear", name)
        break

    # INVALID
    else:
        print(" Invalid choice")