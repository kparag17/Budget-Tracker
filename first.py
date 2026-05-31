import json
import os

# The filename where we will permanently save our data
DATA_FILE = "expenses.json"

def load_expenses():
    if os.path.exists(DATA_FILE):
       with open(DATA_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []
    else:
        return []


def save_expenses(expenses_list):
   with open(DATA_FILE, "w") as file:
    json.dump(expenses_list, file, indent=4)
    pass

def view_expenses(expenses_list):
    print("\n--- Current Expenses ---")
    
    if not expenses_list:
        print("No expenses recorded yet!")
        return

    total = 0.0
    for expense in expenses_list:
        name = expense["name"]
        category = expense["category"]
        amount = expense["amount"]
        print(f" - {name} ({category}):  ₹{amount:.2f}")
        total += amount

    print("-" * 25)
    print(f"Total Spent:  ₹{total:.2f}")


def add_expense(expenses_list):
    print("\n--- Add New Expense ---")
    name = input("Enter expense name (e.g., Lunch): ").strip()
    category = input("Enter category (e.g., Food, Transport): ").strip()
    
    try:
        amount = float(input("Enter amount spent:  ₹"))
    except ValueError:
        print("❌ Invalid price. Expense not added. Please enter a number next time.")
        return
    new_expense = {"name": name , "category": category , "amount": amount} 
    expenses_list.append(new_expense)
    print(f"✅ Added '{name}' successfully!")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Personal Budget Tracker ===")
        print("1. View Expenses & Balance")
        print("2. Add an Expense")
        print("3. Save and Exit")
        
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            view_expenses(expenses)
        elif choice == "2":
            add_expense(expenses)
        elif choice == "3":
            print("\nSaving your data... Goodbye!")
            save_expenses(expenses)
            break # Breaks the infinite loop, closing the program
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if  __name__ == "__main__":
    main()