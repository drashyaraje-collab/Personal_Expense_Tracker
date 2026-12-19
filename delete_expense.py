import csv

def delete_expense():

    print("\n--- DELETE EXPENSE ---")

    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    if not expenses:
        print("No expenses to delete!")
        return

    for number, expense in enumerate(expenses, start=1):

        print(
            number,
            expense["date"],
            expense["category"],
            expense["amount"],
            expense["description"]
        )

    try:
        choice = int(input("\nEnter expense number to delete: "))

        if choice < 1 or choice > len(expenses):
            print("Invalid expense number!")
            return

    except ValueError:
        print("Enter a valid number!")
        return

    deleted = expenses.pop(choice - 1)

    with open("expenses.csv", "w", newline="") as file:

        fields = [
            "date",
            "category",
            "amount",
            "description"
        ]

        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(expenses)

    print("\nExpense deleted successfully!")
    print("Deleted:", deleted["description"])
