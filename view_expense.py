import csv

def view_expenses():

    print("\n--- ALL EXPENSES ---")

    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses found!")
        return

    for number, expense in enumerate(expenses, start=1):

        print("\nExpense Number:", number)
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Amount: Rs.", expense["amount"])
        print("Description:", expense["description"])
