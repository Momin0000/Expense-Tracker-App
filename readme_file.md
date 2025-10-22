# Expense Tracker CLI

A command-line expense tracking system built with Python and MySQL to manage personal finances effectively.

## Features

- **Add Expenses** - Record expenses with amount, category, description, and date
- **View Expenses** - Display all expenses or filter by category/date range
- **Spending Analysis** - Generate category-wise summaries and monthly reports
- **Update/Delete** - Modify or remove expense records
- **Category Management** - Add custom expense categories
- **Input Validation** - Prevents invalid dates, negative amounts, and malformed data

## Technologies Used

- **Python 3.x** - Core programming language
- **MySQL** - Relational database for data storage
- **mysql-connector-python** - Python-MySQL integration library

## Database Schema

### Categories Table
| Column | Type | Description |
|--------|------|-------------|
| id | INT (Primary Key) | Auto-incremented category ID |
| name | VARCHAR(50) | Unique category name |
| created_at | TIMESTAMP | Record creation timestamp |

### Expenses Table
| Column | Type | Description |
|--------|------|-------------|
| id | INT (Primary Key) | Auto-incremented expense ID |
| amount | DECIMAL(10,2) | Expense amount |
| category_id | INT (Foreign Key) | References categories.id |
| description | VARCHAR(255) | Optional expense description |
| expense_date | DATE | Date when expense occurred |
| created_at | TIMESTAMP | Record creation timestamp |

**Relationship:** One-to-Many (One category has many expenses)

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- MySQL Server 5.7 or higher

### Step 1: Install MySQL
1. Download MySQL from [https://dev.mysql.com/downloads/installer/](https://dev.mysql.com/downloads/installer/)
2. Run the installer and complete setup
3. Remember your root password

### Step 2: Create Database
Open MySQL Command Line Client and run:
```sql
CREATE DATABASE expense_tracker;
EXIT;
```

### Step 3: Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker-python.git
cd expense-tracker-python
```

### Step 4: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 5: Configure Database Connection
Open `database.py` and update line 6 with your MySQL credentials:
```python
def __init__(self, host='localhost', user='root', password='YOUR_PASSWORD', database='expense_tracker'):
```
Replace `YOUR_PASSWORD` with your MySQL root password.

### Step 6: Run the Application
```bash
python main.py
```

## Usage

### Main Menu Options
1. **Add Expense** - Enter amount, select category, add description, and specify date
2. **View Expenses** - View all expenses, filter by category, or filter by date range
3. **View Summary** - See spending breakdown by category or monthly summaries
4. **Update Expense** - Modify existing expense details
5. **Delete Expense** - Remove an expense record
6. **Manage Categories** - View or add custom categories
7. **Exit** - Close the application

### Example Workflow
```
1. Select "Add Expense"
2. Choose category (e.g., Food)
3. Enter amount (e.g., 25.50)
4. Add description (e.g., "Lunch at cafe")
5. Enter date (e.g., 2024-03-15)
6. Expense saved successfully
```

## Key SQL Features Demonstrated

- **JOINs** - Combining expenses with category names
- **GROUP BY** - Aggregating spending by category
- **Date Functions** - Filtering by month and year
- **Foreign Keys** - Maintaining referential integrity
- **Parameterized Queries** - Preventing SQL injection

## Project Structure

```
expense-tracker-python/
│
├── database.py           # Database connection and query execution
├── expense_manager.py    # Business logic for expense operations
├── main.py              # CLI interface and user interaction
├── requirements.txt     # Python dependencies
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## Code Architecture

- **Database Layer** (`database.py`) - Handles MySQL connections and raw SQL queries
- **Business Logic Layer** (`expense_manager.py`) - Implements expense management operations
- **Presentation Layer** (`main.py`) - Provides CLI interface with input validation

## Security Features

- Parameterized queries to prevent SQL injection
- Input validation for dates, amounts, and IDs
- Error handling for database connection failures

## Future Enhancements

- Data visualization with charts using matplotlib
- Budget tracking and spending alerts
- Export reports to CSV/PDF
- Multi-user support with authentication
- Web-based interface using Flask
- Recurring expense tracking

## Learning Outcomes

This project demonstrates:
- Database design with proper normalization
- Foreign key relationships and data integrity
- Complex SQL queries with JOINs and aggregations
- Object-oriented programming principles
- Error handling and input validation
- Clean code architecture with separation of concerns

## Author

**Abdul Shafay**  
AI Student | University of Karachi  
[LinkedIn](https://linkedin.com/in/abdul-shafay) | [Email](mailto:abdulshafay.lucky@gmail.com)

## License

This project is open source and available for educational purposes.

## Acknowledgments

Built as a portfolio project to demonstrate database fundamentals and Python-MySQL integration for internship applications.