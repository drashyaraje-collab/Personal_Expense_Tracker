import csv

def calculate_expenses():

    total = 0
    categories = {}

    print("\n--- EXPENSE SUMMARY ---")

    with open("expenses.csv", "r") as file:

        reader = csv.DictReader(file)

        for expense in reader:

            amount = float(expense["amount"])
            category = expense["category"]

            total += amount

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    print("\nTotal Expenses: Rs.", total)

    print("\nCategory-wise Expenses:")

    if not categories:
        print("No expenses available!")
    else:
        for category, amount in categories.items():
            print(category, ": Rs.", amount)
