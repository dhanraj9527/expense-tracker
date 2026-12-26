
import pytest

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense
)


# Create a separate temporary database for each test
@pytest.fixture
def db_path(tmp_path):

    test_db = tmp_path / "test_expenses.db"

    create_table(test_db)

    return test_db


# Test 1: Database table creation
def test_database_creation(db_path):

    expenses = get_expenses(db_path)

    assert len(expenses) == 0


# Test 2: Adding an expense
def test_add_expense(db_path):

    add_expense(
        250,
        "Food",
        "2026-12-26",
        "Lunch",
        db_path
    )

    expenses = get_expenses(db_path)

    assert len(expenses) == 1
    assert expenses[0]["amount"] == 250
    assert expenses[0]["category"] == "Food"


# Test 3: Deleting an expense
def test_delete_expense(db_path):

    add_expense(
        500,
        "Travel",
        "2026-12-26",
        "Cab",
        db_path
    )

    expenses = get_expenses(db_path)

    expense_id = expenses[0]["id"]

    delete_expense(expense_id, db_path)

    expenses = get_expenses(db_path)

    assert len(expenses) == 0


# Test 4: Adding multiple expenses
def test_multiple_expenses(db_path):

    add_expense(
        100,
        "Food",
        "2026-12-26",
        "Breakfast",
        db_path
    )

    add_expense(
        200,
        "Travel",
        "2026-12-26",
        "Bus",
        db_path
    )

    expenses = get_expenses(db_path)

    assert len(expenses) == 2
