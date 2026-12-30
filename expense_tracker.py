expenses = []

while True:
    print("\nExpense Tracker Menu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. category-wise Expenses")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        name = input("Enter expense name: ")
        amount = float(input("Enter expense amount: "))
        category = input("Enter expense category: ")
        expense = {
            'name': name,
            'amount': amount,
            'category': category
        }
        expenses.append(expense)
        print("Expense added successfully!")

    elif choice == '2':
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nRecorded Expenses:")
            for e in expenses:
                print(f"Name: {e['name']}, Amount: ${e['amount']:.2f}, Category: {e['category']}")

    elif choice == '3':
        total = 0
        for e in expenses:
            total = total + e['amount']
        print(f"Total Expenses: ${total:.2f}")

    elif choice == '4':
        category = input("Enter category to view expenses: ")
        total = 0
        for e in expenses:
            if e['category'] == category:
                total += e['amount']
        print(f"Expenses in category '{category}': ${total:.2f}")

    elif choice == '5':
        print("Exiting Expense Tracker. Goodbye jitesh !")
        break

    else:
        print("Invalid choice. Please try again in 1-5 options.")
        