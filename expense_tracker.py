import json
import os

# Load old expenses from file
if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as file:
        expenses = json.load(file)
else:
    expenses = []

def save_expenses():
    # Save expenses to file
    with open("expenses.json", "w") as file:
        json.dump(expenses, file)

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Expense")
    print("4. Category-wise Total")
    print("5. Exit")
    
    choice = input("Choose an option (1-5): ")
    
    if choice == "1":
        name = input("What did you spend on? ")
        amount = float(input("How much? "))
        category = input("Category (Food/Travel/Study/Other): ")
        
        expense = {"name": name, "amount": amount, "category": category}
        expenses.append(expense)
        save_expenses()
        print("Expense added and saved!")
        
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nRecorded Expenses:")
            for e in expenses:
                print(f"Name: {e['name']}, Amount: ${e['amount']:.2f}, Category: {e['category']}")

    elif choice == "3":
        total = 0
        for e in expenses:
            total += e['amount']
        print(f"\nTotal Expense: ${total:.2f}")

    elif choice == "4":
        category = input("Enter category to view expenses: ")
        total = 0
        for e in expenses:
            if e['category'].lower() == category.lower():
                total += e['amount']
        print(f"Expenses in category '{category}': ${total:.2f}")
        
    elif choice == "5":
        print("Exiting Expense Tracker. Goodbye jitesh !")
        break

    else:
        print("Invalid choice. Please try again in 1-5 options.")