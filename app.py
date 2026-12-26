
import streamlit as st
from datetime import date

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense
)


# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="centered"
)

# Initialize database
create_table()

st.title("💰 My Expense Tracker")
st.write("Track and manage your daily expenses.")

st.divider()

# Add Expense Section
st.header("Add New Expense")

amount = st.number_input(
    "Expense Amount (₹)",
    min_value=0.0,
    step=10.0
)

category = st.selectbox(
    "Select Category",
    [
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Entertainment",
        "Healthcare",
        "Other"
    ]
)

expense_date = st.date_input(
    "Expense Date",
    value=date.today()
)

description = st.text_input(
    "Description",
    placeholder="Example: Lunch at restaurant"
)

if st.button("Add Expense"):

    if amount <= 0:
        st.error("Enter an amount greater than zero.")

    elif not description.strip():
        st.error("Please enter a description.")

    else:
        add_expense(
            amount,
            category,
            expense_date.isoformat(),
            description.strip()
        )

        st.success("Expense saved successfully!")

        st.rerun()

st.divider()

# Retrieve expenses from database
expenses = get_expenses()

# Expense Summary
st.header("Expense Summary")

total_expenses = sum(
    expense["amount"] for expense in expenses
)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Expenses", f"₹{total_expenses:.2f}")

with col2:
    st.metric("Transactions", len(expenses))

st.divider()

# Expense History
st.header("Expense History")

if expenses:

    for expense in expenses:

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.write(f"**{expense['description']}**")
                st.caption(
                    f"{expense['category']} | "
                    f"{expense['expense_date']}"
                )

                st.write(f"₹{expense['amount']:.2f}")

            with col2:
                if st.button(
                    "Delete",
                    key=f"delete_{expense['id']}"
                ):
                    delete_expense(expense["id"])
                    st.rerun()

else:
    st.info("No expenses recorded yet.")
