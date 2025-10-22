import mysql.connector
from mysql.connector import Error

class Database:
    """Handles all database connections and operations"""
    
    def __init__(self, host='localhost', user='root', password='', database='expense_tracker'):
        """Initialize database configuration"""
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        """Establish connection to MySQL database"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database
            )
            if self.connection.is_connected():
                return True
        except Error as error:
            print(f"Error connecting to MySQL: {error}")
            return False
    
    def disconnect(self):
        """Close the database connection safely"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
    
    def execute_query(self, query, params=None):
        """
        Execute INSERT, UPDATE, DELETE queries
        Returns True if successful, False otherwise
        """
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return True
        except Error as error:
            print(f"Error executing query: {error}")
            return False
        finally:
            cursor.close()
    
    def fetch_query(self, query, params=None):
        """
        Execute SELECT queries and return results as list of dictionaries
        Each row is returned as a dictionary with column names as keys
        """
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            return result
        except Error as error:
            print(f"Error fetching data: {error}")
            return []
        finally:
            cursor.close()
    
    def create_tables(self):
        """Create database tables if they don't exist"""
        
        # Categories table: stores expense categories like Food, Transport, etc.
        categories_table = """
        CREATE TABLE IF NOT EXISTS categories (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(50) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        
        # Expenses table: stores individual expense records
        # Foreign key links each expense to a category
        expenses_table = """
        CREATE TABLE IF NOT EXISTS expenses (
            id INT AUTO_INCREMENT PRIMARY KEY,
            amount DECIMAL(10, 2) NOT NULL,
            category_id INT NOT NULL,
            description VARCHAR(255),
            expense_date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
        )
        """
        
        self.execute_query(categories_table)
        self.execute_query(expenses_table)
        
        # Insert default categories if table is empty
        check_query = "SELECT COUNT(*) as count FROM categories"
        result = self.fetch_query(check_query)
        
        if result[0]['count'] == 0:
            default_categories = [
                ('Food',), ('Transport',), ('Entertainment',), 
                ('Bills',), ('Shopping',), ('Healthcare',), ('Other',)
            ]
            insert_query = "INSERT INTO categories (name) VALUES (%s)"
            cursor = self.connection.cursor()
            cursor.executemany(insert_query, default_categories)
            self.connection.commit()
            cursor.close()
            print("Default categories created successfully.")
