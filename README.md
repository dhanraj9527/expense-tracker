# Expense Tracker

Expense Tracker is a Streamlit web application for recording and managing personal expenses. It includes user registration and login, expense categorization, transaction history, totals, and expense deletion. Data is stored in PostgreSQL.

## Features

- User registration and login
- Passwords secured with bcrypt hashing
- Per-user expense history
- Expense amount, category, date, and description
- Total expense and transaction count summary
- Expense deletion
- Streamlit Cloud Secrets support

## Tech Stack

- Python
- Streamlit
- PostgreSQL
- psycopg 3
- bcrypt
- python-dotenv

## Prerequisites

- Python 3.10 or newer
- A PostgreSQL database

## Installation

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/dhanraj9527/expense-tracker.git
   cd expense-tracker
   ```

2. Create and activate a virtual environment:

   Windows (PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

Create an `expenses` table in PostgreSQL before starting the application:

```sql
CREATE TABLE IF NOT EXISTS expenses (
    id BIGSERIAL PRIMARY KEY,
    amount NUMERIC(12, 2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    expense_date DATE NOT NULL,
    description TEXT NOT NULL
);
```

The application creates the `users` table and adds the `user_id` foreign-key column to `expenses` automatically.

Create a `.env` file in the project root:

```dotenv
DATABASE_URL=postgresql://username:password@host:5432/database_name
```

For Streamlit Community Cloud, configure `DATABASE_URL` under **App settings > Secrets** instead of using a `.env` file:

```toml
DATABASE_URL = "postgresql://username:password@host:5432/database_name"
```

## Run the Application

From the project directory, run:

```bash
streamlit run app.py
```

Streamlit will normally open the application at `http://localhost:8501`.

## Usage

1. Open the application.
2. Register with a name, email, and password of at least eight characters.
3. Log in.
4. Add an expense with an amount, category, date, and description.
5. View the total expense, transaction count, and expense history.
6. Delete an expense using its delete button.
7. Use **Logout** to end the session.

## Project Structure

```text
app.py          Streamlit user interface
database.py     PostgreSQL connection and database operations
requirements.txt Python dependencies
expenses.db     Existing local database artifact
test_*.py       Test files
```

## Notes

- Keep `DATABASE_URL` and database credentials private. Do not commit `.env` or secrets.
- Expense amounts are displayed in Indian rupees (`₹`) in the interface.
- The application uses Streamlit session state for the logged-in user; logging out clears that state.
- Database migration/setup behavior may require the PostgreSQL user to have permission to create tables and alter `expenses`.
