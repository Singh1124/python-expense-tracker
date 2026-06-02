
expenses = []

def add_expenses(expenses):
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    category = input("category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    
    for expense in expenses:
        print(

            f"{expense['name']} | "
            f"{expense['amount']}€ |"
            f"{expense['category']}"
        )

def total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense['amount']

    print(f"Total spent: {total}€")

def search_category(expenses):
    category = input("Enter category: ")

    for expense in expenses:
        if expense['category'].lower() == category.lower():
            print(expense)

def save_expenses(expenses):
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            line = (
                f"{expense['name']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )
    print("Expenses saved.")

def load_expenses():
    expenses = []

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                name, amount, category = line.strip().split(",")

                expenses.append({
                    "name": name,
                    "amount": float(amount),
                    "category": category
                })
    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses 


def menu():
    expenses = load_expenses()

    while True:
        print("Hello! Users -- Welcome To --")
        print("\n==__-- Expense Tracker --__==")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Total Spending")
        print("4. Search category")
        print("5. Save")
        print("6. Exit")

        choice = input("choose: ")

        if choice == "1":
            add_expenses(expenses)
        
        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)
        
        elif choice == "4":
            search_category(expenses)
        
        elif choice == "5":
            save_expenses(expenses)
        
        elif choice == "6":
            save_expenses(expenses)
            print("Goodbye!")
            break

        else:
            print("Invalid option")

if __name__ == "__main__":
    menu()