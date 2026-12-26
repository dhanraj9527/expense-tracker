
import sqlite3


# Establish database connection
def get_connection(db_path="expenses.db"):

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row

    return connection


# Create expenses table
def create_table(db_path="expenses.db"):

    connection = get_connection(db_path)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            expense_date TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Add expense
def add_expense(
    amount,
    category,
    expense_date,
    description,
    db_path="expenses.db"
):

    connection = get_connection(db_path)

    connection.execute(
        """
        INSERT INTO expenses
        (amount, category, expense_date, description)
        VALUES (?, ?, ?, ?)
        """,
        (amount, category, expense_date, description)
    )

    connection.commit()
    connection.close()


# Retrieve expenses
def get_expenses(db_path="expenses.db"):

    connection = get_connection(db_path)

    expenses = connection.execute(
        """
        SELECT * FROM expenses
        ORDER BY expense_date DESC, id DESC
        """
    ).fetchall()

    connection.close()

    return expenses


# Delete expense
def delete_expense(expense_id, db_path="expenses.db"):

    connection = get_connection(db_path)

    connection.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()
