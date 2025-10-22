from expense_manager import ExpenseManager
from datetime import datetime
import sys

def print_header(text):
    
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)
    "For table format : "
def print_expenses(expenses):
    
    if not expenses:
        print("\nNo expenses found.")
        return
    
    # Print table headers
    print("\n{:<5} {:<12} {:<15} {:<25} {:<12}".format(
        "ID", "Amount", "Category", "Description", "Date"
    ))
    print("-" * 75)
    
    # Print each expense row
    for expense in expenses:
        print("{:<5} ${:<11.2f} {:<15} {:<25} {:<12}".format(
            expense['id'],
            float(expense['amount']),
            expense['category'][:15],
            expense['description'][:25] if expense['description'] else 'N/A',
            str(expense['expense_date'])
        ))

    "For avalaible categories : "
def display_categories(manager):
    categories = manager.get_all_categories()
    print("\nAvailable Categories:")
    print("-" * 30)
    for category in categories:
        print(f"{category['id']}. {category['name']}")
    return categories

def get_valid_date(prompt):
    """
    g., 2024-03-15)
    """
    while True:
        date_string = input(prompt)
        try:
            date_object = datetime.strptime(date_string, '%Y-%m-%d')
            return date_object.date()
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD (e.g., 2024-03-15)")

def get_valid_amount(prompt):
    """
    Keep asking for amount until user provides valid positive number
    Prevents negative or zero amounts
    """
    while True:
        try:
            amount = float(input(prompt))
            if amount <= 0:
                print("Amount must be greater than 0")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number (e.g., 50.00)")

def add_expense_menu(manager):
    """Handle the process of adding a new expense"""
    print_header("ADD NEW EXPENSE")
    
    # Show categories so user knows which ID to choose
    categories = display_categories(manager)
    
    try:
        # Get category selection
        category_id = int(input("\nSelect category ID: "))
        if not any(cat['id'] == category_id for cat in categories):
            print("Invalid category ID. Please try again.")
            return
        
        # Get expense details from user
        amount = get_valid_amount("Enter amount: $")
        description = input("Enter description (optional): ").strip()
        expense_date = get_valid_date("Enter date (YYYY-MM-DD): ")
        
        # Save to database
        manager.add_expense(amount, category_id, description, expense_date)
    except ValueError:
        print("Invalid input. Please enter numbers for category ID.")

def view_expenses_menu(manager):
    """Display menu for viewing expenses with different filters"""
    print_header("VIEW EXPENSES")
    print("1. View all expenses")
    print("2. View by category")
    print("3. View by date range")
    print("4. Back to main menu")
    
    choice = input("\nEnter choice: ").strip()
    
    if choice == '1':
        # Show all expenses without any filter
        expenses = manager.view_all_expenses()
        print_expenses(expenses)
    
    elif choice == '2':
        # Filter by specific category
        categories = display_categories(manager)
        try:
            category_id = int(input("\nSelect category ID: "))
            expenses = manager.view_expenses_by_category(category_id)
            print_expenses(expenses)
        except ValueError:
            print("Invalid category ID")
    
    elif choice == '3':
        # Filter by date range
        start_date = get_valid_date("Enter start date (YYYY-MM-DD): ")
        end_date = get_valid_date("Enter end date (YYYY-MM-DD): ")
        expenses = manager.view_expenses_by_date_range(start_date, end_date)
        print_expenses(expenses)

def view_summary_menu(manager):
    """Display spending analysis and summaries"""
    print_header("SPENDING SUMMARY")
    print("1. Category summary (all time)")
    print("2. Monthly summary")
    print("3. Back to main menu")
    
    choice = input("\nEnter choice: ").strip()
    
    if choice == '1':
        # Show total spending grouped by category
        summary = manager.get_category_summary()
        if not summary:
            print("\nNo expenses recorded yet.")
            return
        
        print("\n{:<20} {:<15} {:<10}".format("Category", "Total Spent", "Count"))
        print("-" * 50)
        total = 0
        for item in summary:
            amount = float(item['total_spent'])
            total += amount
            print("{:<20} ${:<14.2f} {:<10}".format(
                item['category'], amount, item['count']
            ))
        print("-" * 50)
        print(f"{'TOTAL':<20} ${total:<14.2f}")
    
    elif choice == '2':
        # Show spending for a specific month
        try:
            year = int(input("Enter year (YYYY): "))
            month = int(input("Enter month (1-12): "))
            
            if month < 1 or month > 12:
                print("Invalid month. Must be between 1 and 12.")
                return
            
            summary, total = manager.get_monthly_summary(year, month)
            
            if not summary:
                print(f"\nNo expenses found for {year}-{month:02d}")
                return
            
            print(f"\nSummary for {year}-{month:02d}:")
            print("\n{:<20} {:<15}".format("Category", "Total Spent"))
            print("-" * 40)
            
            for item in summary:
                print("{:<20} ${:<14.2f}".format(
                    item['category'], float(item['total_spent'])
                ))
            print("-" * 40)
            print(f"{'TOTAL':<20} ${float(total):<14.2f}")
            
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

def delete_expense_menu(manager):
    """Handle deleting an expense with confirmation"""
    print_header("DELETE EXPENSE")
    
    # Show all expenses so user can see IDs
    expenses = manager.view_all_expenses()
    print_expenses(expenses)
    
    if not expenses:
        return
    
    try:
        expense_id = int(input("\nEnter expense ID to delete (0 to cancel): "))
        if expense_id == 0:
            return
        
        # Confirm before deleting to prevent accidents
        confirm = input(f"Are you sure you want to delete expense #{expense_id}? (yes/no): ")
        if confirm.lower() == 'yes':
            manager.delete_expense(expense_id)
    except ValueError:
        print("Invalid expense ID. Please enter a number.")

def update_expense_menu(manager):
    """Handle updating an existing expense"""
    print_header("UPDATE EXPENSE")
    
    # Show all expenses so user can see IDs
    expenses = manager.view_all_expenses()
    print_expenses(expenses)
    
    if not expenses:
        return
    
    try:
        expense_id = int(input("\nEnter expense ID to update (0 to cancel): "))
        if expense_id == 0:
            return
        
        # Get new values for the expense
        categories = display_categories(manager)
        
        category_id = int(input("\nSelect new category ID: "))
        if not any(cat['id'] == category_id for cat in categories):
            print("Invalid category ID")
            return
        
        amount = get_valid_amount("Enter new amount: $")
        description = input("Enter new description: ").strip()
        expense_date = get_valid_date("Enter new date (YYYY-MM-DD): ")
        
        # Update in database
        manager.update_expense(expense_id, amount, category_id, description, expense_date)
    except ValueError:
        print("Invalid input. Please enter valid numbers.")

def manage_categories_menu(manager):
    """Handle viewing and adding categories"""
    print_header("MANAGE CATEGORIES")
    print("1. View all categories")
    print("2. Add new category")
    print("3. Back to main menu")
    
    choice = input("\nEnter choice: ").strip()
    
    if choice == '1':
        display_categories(manager)
    elif choice == '2':
        category_name = input("Enter new category name: ").strip()
        if category_name:
            manager.add_category(category_name)
        else:
            print("Category name cannot be empty")

def main():
    """Main program loop - entry point of the application"""
    
    # Try to initialize database connection
    try:
        manager = ExpenseManager()
    except Exception as error:
        print(f"Error: {error}")
        print("\nMake sure:")
        print("1. MySQL is running")
        print("2. Database 'expense_tracker' exists")
        print("3. Your MySQL credentials in database.py are correct")
        sys.exit(1)
    
    # Main menu loop
    while True:
        print_header("EXPENSE TRACKER")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Manage Categories")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '1':
            add_expense_menu(manager)
        elif choice == '2':
            view_expenses_menu(manager)
        elif choice == '3':
            view_summary_menu(manager)
        elif choice == '4':
            update_expense_menu(manager)
        elif choice == '5':
            delete_expense_menu(manager)
        elif choice == '6':
            manage_categories_menu(manager)
        elif choice == '7':
            print("\nThank you for using Expense Tracker!")
            manager.close()
            break
        else:
            print("\nInvalid choice. Please enter a number between 1-7.")
        
        input("\nPress Enter to continue...")

# This runs when the script is executed directly
if __name__ == "__main__":
    main()
