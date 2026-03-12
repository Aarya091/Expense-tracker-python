


import csv
from datetime import date
expenses = []

def load_expenses():
    try:
        with open("expenses.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                expenses.append({
    "amount": float(row[0]),
    "category": row[1],
    "date": row[2]
})
    except FileNotFoundError:
        pass

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category: ")

    today = date.today()

    expense = {
        "amount": amount,
        "category": category,
        "date": str(today)
    }

    expenses.append(expense)

    with open("expenses.csv", "a", newline="") as file:
     writer = csv.writer(file)
     writer.writerow([amount, category, str(today)])

    print("Expense added successfully!")

def view_expenses():
    if len(expenses) == 0:
        print(expense["date"], expense["category"], ":", expense["amount"])

    else:
        for expense in expenses:
            print(expense["date"], expense["category"], ":", expense["amount"])

def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("Total spending:", total)

def category_summary():
    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\nSpending by Category:")
    for category, total in summary.items():
        print(category, ":", total)


load_expenses()

while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Category Summary")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
     category_summary()

    elif choice == "5":
     print("Goodbye!")
    break

else:
    print("Invalid option") 