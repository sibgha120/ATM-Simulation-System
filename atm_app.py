import streamlit as st
import hashlib

# Initialize session state
if "balance" not in st.session_state:
    st.session_state.balance = 50000

if "transaction_history" not in st.session_state:
    st.session_state.transaction_history = []

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "attempts" not in st.session_state:
    st.session_state.attempts = 3

if "account_locked" not in st.session_state:
    st.session_state.account_locked = False

# Stored PIN
stored_pin_hash = hashlib.sha256("1234".encode()).hexdigest()


def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


st.title("🏧 ATM Simulation System")

# Login Screen
if not st.session_state.logged_in:

    if st.session_state.account_locked:
        st.error("Account locked due to 3 incorrect attempts.")

    else:
        st.subheader("Login")

        pin = st.text_input("Enter 4-digit PIN", type="password")

        if st.button("Login"):

            if len(pin) == 4 and pin.isdigit():

                if hash_pin(pin) == stored_pin_hash:
                    st.session_state.logged_in = True
                    st.success("Login Successful!")
                    st.rerun()

                else:
                    st.session_state.attempts -= 1

                    st.error(
                        f"Incorrect PIN. Attempts left: {st.session_state.attempts}"
                    )

                    if st.session_state.attempts == 0:
                        st.session_state.account_locked = True
                        st.error("Account Locked!")

            else:
                st.warning("PIN must contain exactly 4 digits.")

# ATM Dashboard
else:

    st.success("Welcome to ATM Dashboard")

    menu = st.sidebar.selectbox(
        "Select Option",
        [
            "Balance Inquiry",
            "Cash Deposit",
            "Cash Withdrawal",
            "Transaction History",
            "Logout"
        ]
    )

    if menu == "Balance Inquiry":
        st.subheader("Current Balance")
        st.info(f"Rs. {st.session_state.balance}")

    elif menu == "Cash Deposit":

        st.subheader("Deposit Money")

        amount = st.number_input(
            "Enter Amount",
            min_value=1,
            step=100
        )

        if st.button("Deposit"):

            st.session_state.balance += amount

            st.session_state.transaction_history.append(
                f"Deposited Rs. {amount}"
            )

            st.success(f"Rs. {amount} Deposited Successfully")

    elif menu == "Cash Withdrawal":

        st.subheader("Withdraw Money")

        amount = st.number_input(
            "Enter Withdrawal Amount",
            min_value=1,
            step=100
        )

        if st.button("Withdraw"):

            if amount % 100 != 0:
                st.error("Amount must be a multiple of 100.")

            elif amount > st.session_state.balance:
                st.error("Insufficient Balance.")

            else:
                st.session_state.balance -= amount

                st.session_state.transaction_history.append(
                    f"Withdrew Rs. {amount}"
                )

                st.success(f"Rs. {amount} Withdrawn Successfully")

    elif menu == "Transaction History":

        st.subheader("Transaction History")

        if len(st.session_state.transaction_history) == 0:
            st.info("No Transactions Yet")

        else:
            for transaction in st.session_state.transaction_history:
                st.write(transaction)

    elif menu == "Logout":

        st.session_state.logged_in = False
        st.success("Logged Out Successfully")
        st.rerun()
