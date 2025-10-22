from database import Database
from datetime import datetime

class ExpenseManager:
    """Manages all expense-related operations and business logic"""
    
    def __init__(self):
        """Initialize database connection and create tables"""
        self.db = Database()
        if not self.db.connect():
            raise Exception("Failed to connect to database")
        self.db.create_tables()
    
    def add_expense(self, amount, category_id, description, expense_date):
        """
        Add a new expense to the database
        
        Parameters:
        - amount: expense amount (decimal)
        - category_id: ID of the category this expense belongs to
        - description: optional description of the expense
        - expense_date: date when expense occurred
        """
        query = """
        INSERT INTO expenses (amount, category_id, description, expense_date)
        VALUES (%s, %s, %s, %s)
        """
        params = (amount, category_id, description, expense_date)
        
        if self.db.execute_query(query, params):
            print("\n✓ Expense added successfully!")
            return True
        else:
            print("\n✗ Failed to add expense.")
            return False
    
    def view_all_expenses(self):
        """
        Retrieve all expenses with their category names
        Uses JOIN to combine expenses and categories tables
        """
        query = """
        SELECT e.id, e.amount, c.name as category, e.description, 
               e.expense_date, e.created_at
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        ORDER BY e.expense_date DESC
        """
        expenses = self.db.fetch_query(query)
        return expenses
    
    def view_expenses_by_category(self, category_id):
        """
        Filter expenses by specific category
        Useful for seeing spending patterns in one category
        """
        query = """
        SELECT e.id, e.amount, c.name as category, e.description, 
               e.expense_date, e.created_at
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        WHERE e.category_id = %s
        ORDER BY e.expense_date DESC
        """
        expenses = self.db.fetch_query(query, (category_id,))
        return expenses
    
    def view_expenses_by_date_range(self, start_date, end_date):
        """
        Filter expenses between two dates
        Helpful for weekly or monthly reviews
        """
        query = """
        SELECT e.id, e.amount, c.name as category, e.description, 
               e.expense_date, e.created_at
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        WHERE e.expense_date BETWEEN %s AND %s
        ORDER BY e.expense_date DESC
        """
        expenses = self.db.fetch_query(query, (start_date, end_date))
        return expenses
    
    def get_category_summary(self):
        """
        Get total spending per category (all time)
        Uses GROUP BY to aggregate data by category
        """
        query = """
        SELECT c.name as category, SUM(e.amount) as total_spent, COUNT(e.id) as count
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        GROUP BY c.id, c.name
        ORDER BY total_spent DESC
        """
        summary = self.db.fetch_query(query)
        return summary
    
    def get_monthly_summary(self, year, month):
        """
        Get spending summary for a specific month
        Returns both category breakdown and total amount
        """
        # Get spending by category for the month
        query = """
        SELECT c.name as category, SUM(e.amount) as total_spent
        FROM expenses e
        JOIN categories c ON e.category_id = c.id
        WHERE YEAR(e.expense_date) = %s AND MONTH(e.expense_date) = %s
        GROUP BY c.id, c.name
        ORDER BY total_spent DESC
        """
        summary = self.db.fetch_query(query, (year, month))
        
        # Get total spending for the month
        total_query = """
        SELECT SUM(amount) as total
        FROM expenses
        WHERE YEAR(expense_date) = %s AND MONTH(expense_date) = %s
        """
        total_result = self.db.fetch_query(total_query, (year, month))
        total = total_result[0]['total'] if total_result[0]['total'] else 0
        
        return summary, total
    
    def delete_expense(self, expense_id):
        """
        Remove an expense from the database
        Takes expense ID as parameter
        """
        query = "DELETE FROM expenses WHERE id = %s"
        if self.db.execute_query(query, (expense_id,)):
            print("\n✓ Expense deleted successfully!")
            return True
        else:
            print("\n✗ Failed to delete expense.")
            return False
    
    def update_expense(self, expense_id, amount, category_id, description, expense_date):
        """
        Update an existing expense record
        All fields can be modified
        """
        query = """
        UPDATE expenses 
        SET amount = %s, category_id = %s, description = %s, expense_date = %s
        WHERE id = %s
        """
        params = (amount, category_id, description, expense_date, expense_id)
        
        if self.db.execute_query(query, params):
            print("\n✓ Expense updated successfully!")
            return True
        else:
            print("\n✗ Failed to update expense.")
            return False
    
    def get_all_categories(self):
        """Retrieve all available expense categories"""
        query = "SELECT id, name FROM categories ORDER BY name"
        return self.db.fetch_query(query)
    
    def add_category(self, category_name):
        """
        Add a new expense category
        Category names must be unique
        """
        query = "INSERT INTO categories (name) VALUES (%s)"
        if self.db.execute_query(query, (category_name,)):
            print(f"\n✓ Category '{category_name}' added successfully!")
            return True
        else:
            print(f"\n✗ Failed to add category. It might already exist.")
            return False
    
    def close(self):
        """Close database connection when done"""
        self.db.disconnect()
