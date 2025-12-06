expenses = []  


#  Function to Add Expense 
def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, Shopping, etc): ")
    note = input("Enter note: ")

    expense = {"amount": amount, "category": category, "note": note}
    expenses.append(expense)
    print("Expense added successfully!\n")


# Function to View All Expenses 
def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded.\n")
        return

    print("\n----- All Expenses -----")
    for e in expenses:
        print(f"Amount: ₹{e['amount']}, Category: {e['category']}, Note: {e['note']}")
    print()


# Function to Calculate Total Expense 
def total_expense():
    total = sum(e['amount'] for e in expenses)
    print(f"\nTotal Expense: ₹{total}\n")


# Function to Search by Category
def search_category():
    category = input("Enter category to search: ")

    found = False
    for e in expenses:
        if e['category'].lower() == category.lower():
            print(f"Amount: ₹{e['amount']}, Note: {e['note']}")
            found = True

    if not found:
        print("No expense found in this category.\n")
    else:
        print()


# Main Menu
while True:
    print("------ Expense Tracker ------")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Total Expense")
    print("4. Search by Category")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        search_category()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.\n")
