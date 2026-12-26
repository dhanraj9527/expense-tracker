
import os

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

# Load environment variables from the local .env file
load_dotenv()



def get_connection():
    """Connect using local .env or Streamlit Cloud secrets."""

    database_url = os.getenv("DATABASE_URL")

    # If the environment variable is unavailable,
    # try Streamlit Cloud secrets.
    if not database_url:
        try:
            import streamlit as st
            database_url = st.secrets["DATABASE_URL"]
        except Exception as error:
            raise RuntimeError(
                "DATABASE_URL is missing. Configure it in .env "
                "or Streamlit Cloud Secrets."
            ) from error

    return psycopg.connect(
        database_url,
        row_factory=dict_row
    )



def create_table():
    """Create the expenses table if it doesn't exist."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS expenses (
                    id BIGSERIAL PRIMARY KEY,
                    amount NUMERIC(10, 2) NOT NULL
                        CHECK (amount > 0),
                    category VARCHAR(50) NOT NULL,
                    expense_date DATE NOT NULL,
                    description TEXT NOT NULL
                )
            """)


def add_expense(amount, category, expense_date, description):
    """Insert a new expense into PostgreSQL."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO expenses
                (amount, category, expense_date, description)
                VALUES (%s, %s, %s, %s)
                """,
                (amount, category, expense_date, description)
            )


def get_expenses():
    """Retrieve all expenses, newest first."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT *
                FROM expenses
                ORDER BY expense_date DESC, id DESC
            """)

            return cursor.fetchall()


def delete_expense(expense_id):
    """Delete an expense using its ID."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM expenses WHERE id = %s",
                (expense_id,)
            )
