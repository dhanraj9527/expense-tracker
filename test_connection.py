
from database import get_connection, create_table

try:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version()")
            result = cursor.fetchone()

            print("Connected to Neon PostgreSQL!")
            print(result["version"])

    create_table()
    print("Expenses table created successfully!")

except Exception as error:
    print("Database connection failed:")
    print(error)
