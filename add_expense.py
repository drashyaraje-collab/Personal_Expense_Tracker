import csv
from datetime import date

def add_expense():

    print("\n--- ADD NEW EXPENSE ---")

    expense_date = input("Enter date (YYYY-MM-DD): ")

    try:
        date.fromisoformat(expense_date)
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive!")
            return

    except ValueError:
        print("Enter a valid amount!")
        return

    description = input("Enter description: ")

    with open("expenses.csv", "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            expense_date,
            category,
            amount,
            description
        ])

    print("\nExpense added successfully!")
