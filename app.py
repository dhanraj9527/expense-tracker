
import streamlit as st
from datetime import date

from database import (
    create_table,
    add_expense,
    get_expenses,
    delete_expense,
    register_user,
    authenticate_user
)


# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="centered"
)

# Initialize database
create_table()


# Initialize login session
if "user" not in st.session_state:
    st.session_state.user = None

# Show authentication screen if user is not logged in
if st.session_state.user is None:

    st.title("Welcome to Expense Tracker")

    login_tab, register_tab = st.tabs(
        ["Login", "Register"]
    )

    # LOGIN
    with login_tab:

        st.subheader("Login to your account")

        with st.form("login_form"):

            email = st.text_input("Email")
            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button("Login")

            if login_button:
                if not email.strip() or not password:
                    st.error("Enter email and password.")

                else:
                    with st.spinner("Logging you in..."):
                        user = authenticate_user(email, password)

                    if user:
                        st.session_state.user = user
                        st.success("Login successful!")
                        st.rerun()

                    else:
                        st.error("Invalid email or password.")

    # REGISTER
    with register_tab:

        st.subheader("Create a new account")

        with st.form("register_form"):

            name = st.text_input("Full Name")
            email = st.text_input("Email", key="register_email")
            password = st.text_input(
                "Password",
                type="password",
                key="register_password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password"
            )

            register_button = st.form_submit_button(
                "Create Account"
            )

            if register_button:

                if not name.strip() or not email.strip() or not password:
                    st.error("All fields are required.")

                elif password != confirm_password:
                    st.error("Passwords do not match.")

                elif len(password) < 8:
                    st.error("Password must contain at least 8 characters.")

                else:
                    with st.spinner("Creating your account..."):
                        user_id = register_user(
                            name,
                            email,
                            password
                        )

                    if user_id:
                        st.success(
                            "Account created successfully! Please login."
                        )
                    else:
                        st.error(
                            "This email is already registered."
                        )

    st.stop()

# Get logged-in user
user = st.session_state.user
user_id = user["id"]

col1, col2 = st.columns([3, 1])

with col1:
    st.title(f"💰 {user['name']}'s Expense Tracker")

with col2:
    if st.button("Logout"):
        st.session_state.user = None
        st.rerun()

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
        with st.spinner("Saving expense..."):
            add_expense(
                user_id,
                amount,
                category,
                expense_date.isoformat(),
                description.strip()
            )

        st.success("Expense saved successfully!")
        st.rerun()

st.divider()

# Retrieve expenses from database
expenses = get_expenses(user_id)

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
                    with st.spinner("Deleting expense..."):
                        delete_expense(user_id, expense["id"])

                    st.success("Expense deleted successfully!")
                    st.rerun()

else:
    st.info("No expenses recorded yet.")
