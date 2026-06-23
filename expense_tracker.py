expenses = []
def add_expense(): #Add an expense
    amount = float(input("Enter the expense amount: "))
    category = input("Enter the expense category: ")
    description = input("Enter the description for the expense: ")
    expense={
        "amount": amount,
        "category": category,
        "description": description
        }
    expenses.append(expense)
    print("Expense added successfully!")
#add_expense()

def view_expenses(): #To view the added expenses
    for expense in expenses:
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print()
#view_expenses()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Search by Category")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
       add_expense()

    elif choice == 2:
       view_expenses()

    elif choice == 3:
        total = sum(expense["amount"] for expense in expenses)
        print("Total Spending: ", total)

    elif choice == 4:
        search_category = input("Enter the category to search: ")
        found_expenses = [expense for expense in expenses if expense["category"] == search_category]
        if found_expenses:
            for expense in found_expenses:
                print("Amount:", expense["amount"])
                print("Category:", expense["category"])
                print("Description:", expense["description"])
                print()
        else:
            print("No expenses found for the category:", search_category)

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please try again.")