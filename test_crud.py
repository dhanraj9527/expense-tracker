
from datetime import date
from uuid import uuid4

from database import (
    add_expense,
    get_expenses,
    delete_expense
)

description = f"Temporary test {uuid4()}"
expense_id = None

try:
    # CREATE: Add a temporary expense
    add_expense(
        123.45,
        "Testing",
        date.today(),
        description
    )

    print("CREATE: Expense added successfully!")

    # READ: Find the expense we just added
    expenses = get_expenses()

    matching_expense = next(
        (expense for expense in expenses
         if expense["description"] == description),
        None
    )

    assert matching_expense is not None
    expense_id = matching_expense["id"]

    print("READ: Expense retrieved successfully!")
    print("Expense:", matching_expense)

    # DELETE: Remove the temporary expense
    delete_expense(expense_id)
    expense_id = None

    print("DELETE: Expense deleted successfully!")

    # VERIFY: Confirm it no longer exists
    expenses = get_expenses()

    assert not any(
        expense["description"] == description
        for expense in expenses
    )

    print("VERIFY: Expense no longer exists!")

finally:
    # Clean up if an earlier step fails
    if expense_id is not None:
        delete_expense(expense_id)
