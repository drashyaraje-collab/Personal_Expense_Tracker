from add_expense import add_expense
from view_expense import view_expenses
from calculate_expense import calculate_expenses
from delete_expense import delete_expense


def main():

    while True:

        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Expenses")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            calculate_expenses()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
