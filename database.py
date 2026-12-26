
import os
import bcrypt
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
    """Create users and expenses tables."""

    with get_connection() as connection:
        with connection.cursor() as cursor:

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id BIGSERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            cursor.execute("""
                ALTER TABLE expenses
                ADD COLUMN IF NOT EXISTS user_id BIGINT
                REFERENCES users(id) ON DELETE CASCADE
            """)

            # Require every expense to belong to a user.
            cursor.execute("""
                ALTER TABLE expenses
                ALTER COLUMN user_id SET NOT NULL
            """)




def add_expense(user_id, amount, category, expense_date, description):
    """Insert an expense for a specific user."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO expenses
                (user_id, amount, category, expense_date, description)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (user_id, amount, category, expense_date, description)
            )




def get_expenses(user_id):
    """Retrieve expenses belonging to a specific user."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT *
                FROM expenses
                WHERE user_id = %s
                ORDER BY expense_date DESC, id DESC
                """,
                (user_id,)
            )

            return cursor.fetchall()



def delete_expense(user_id, expense_id):
    """Delete an expense belonging to a specific user."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM expenses
                WHERE id = %s AND user_id = %s
                """,
                (expense_id, user_id)
            )


def register_user(name, email, password):
    """Register a new user with a securely hashed password."""

    password_bytes = password.encode("utf-8")

    # Generate a secure password hash
    password_hash = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    ).decode("utf-8")

    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO users (name, email, password_hash)
                    VALUES (%s, %s, %s)
                    RETURNING id
                    """,
                    (name.strip(), email.strip().lower(), password_hash)
                )

                user = cursor.fetchone()
                return user["id"]

    except psycopg.errors.UniqueViolation:
        return None


def authenticate_user(email, password):
    """Authenticate a user using email and password."""

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, name, email, password_hash
                FROM users
                WHERE email = %s
                """,
                (email.strip().lower(),)
            )

            user = cursor.fetchone()

            if not user:
                return None

            password_bytes = password.encode("utf-8")
            stored_hash = user["password_hash"].encode("utf-8")

            if bcrypt.checkpw(password_bytes, stored_hash):
                return {
                    "id": user["id"],
                    "name": user["name"],
                    "email": user["email"]
                }

            return None
