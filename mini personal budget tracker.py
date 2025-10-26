# Personal Budget Tracker

# Initialize data structures
transactions = []

def add_transaction():
    print("\nAdd a Transaction")
    t_type = input("Type (income/expense): ").strip().lower()
    if t_type not in ['income', 'expense']:
        print("Invalid type! Must be 'income' or 'expense'.")
        return
    amount = input("Amount: ")
    try:
        amount = float(amount)
    except ValueError:
        print("Invalid amount!")
        return
    category = input("Category (e.g., food, rent, salary): ").strip()
    transactions.append({
        'type': t_type,
        'amount': amount,
        'category': category
    })
    print(f"{t_type.capitalize()} of {amount} added under '{category}'.")

def view_summary():
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'income')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'expense')
    balance = total_income - total_expense

    print("\n--- Budget Summary ---")
    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expense:.2f}")
    print(f"Balance: ${balance:.2f}")
    
    # Expense breakdown by category
    expenses_by_category = {}
    for t in transactions:
        if t['type'] == 'expense':
            expenses_by_category[t['category']] = expenses_by_category.get(t['category'], 0) + t['amount']
    
    print("\nExpenses by Category:")
    for cat, amt in expenses_by_category.items():
        print(f"{cat}: ${amt:.2f}")

def main():
    while True:
        print("\nPersonal Budget Tracker")
        print("1. Add Transaction")
        print("2. View Summary")
        print("3. Exit")
        choice = input("Choose an option: ").strip()
        
        if choice == '1':
            add_transaction()
        elif choice == '2':
            view_summary()
        elif choice == '3':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
