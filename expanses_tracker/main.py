from storage import SQLiteStorage 
from models import Expense

def main_menu(storage):
    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Up1date Expense")
        print("5. Delete Expense")
        print("6. Calculate Total")
        print("7. Export to CSV")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category: ")
            amount = float(input("Enter amount: "))
            description = input("Enter description: ")
            expense = Expense(date, category, amount, description)
            storage.add_expense(expense)
            print("Expense added successfully!")

        elif choice == "2":
            expenses = storage.get_all_expenses()
            for e in expenses:
                print(f"{e.expense_id}: {e.date} | {e.category} | ${e.amount} | {e.description}")

        elif choice == "3":
            start_date = input("Start date (YYYY-MM-DD) or leave blank: ") or None
            end_date = input("End date (YYYY-MM-DD) or leave blank: ") or None
            category = input("Category or leave blank: ") or None
            filtered = storage.filter_expenses(start_date, end_date, category)
            for e in filtered:
                print(f"{e.expense_id}: {e.date} | {e.category} | ${e.amount} | {e.description}")

        elif choice == "4":
            expenses = storage.get_all_expenses()
            for e in expenses:
                print(f"{e.id}: {e.date} | {e.category} | ${e.amount} | {e.description}")
            expense_id = int(input("Enter ID to update: "))
            new_date = input("Enter new date: ")
            new_category = input("Enter new category: ")
            new_amount = float(input("Enter new amount: "))
            new_description = input("Enter new description: ")
            updated_expense = Expense(new_date, new_category, new_amount, new_description, expense_id)
            storage.update_expense(updated_expense)
            print("Expense updated successfully!")

        elif choice == "5":
            expenses = storage.get_all_expenses()
            for e in expenses:
                print(f"{e.expense_id}: {e.date} | {e.category} | ${e.amount} | {e.description}")
            expense_id = int(input("Enter ID to delete: "))
            storage.delete_expense(expense_id)
            print("Expense deleted successfully!")

        elif choice == "6":
            start_date = input("Start date (YYYY-MM-DD) or leave blank: ") or None
            end_date = input("End date (YYYY-MM-DD) or leave blank: ") or None
            category = input("Category or leave blank: ") or None
            total = storage.total_expenses(start_date, end_date, category)
            print(f"Total expenses: ${total}")

        elif choice == "7":
            file_name = input("Enter CSV file name or leave blank for default: ") or "expenses_export.csv"
            start_date = input("Start date (YYYY-MM-DD) or leave blank: ") or None
            end_date = input("End date (YYYY-MM-DD) or leave blank: ") or None
            category = input("Category or leave blank: ") or None
            storage.export_to_csv(file_name, start_date, end_date, category)

        elif choice == "8":
            print("Exiting...")
            break

        else:
            print("Invalid choice! Please enter 1-8.")

if __name__ == "__main__":
    storage = SQLiteStorage()
    main_menu(storage)
