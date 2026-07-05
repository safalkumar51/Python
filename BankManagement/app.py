import streamlit as st

from main import Bank, BankError


@st.cache_resource
def get_bank() -> Bank:
    return Bank()


def show_account(account: dict) -> None:
    st.subheader(account["name"])
    col1, col2, col3 = st.columns(3)
    col1.metric("Account No", account["accountNo"])
    col2.metric("Age", account["age"])
    col3.metric("Balance", f"{float(account['balance']):.2f}")
    st.write(f"**Email:** {account['email']}")


st.set_page_config(page_title="Banwari Bank", page_icon="B", layout="centered")

bank = get_bank()

st.title("Banwari Bank")
st.caption("Simple bank account management")

create_tab, deposit_tab, withdraw_tab, details_tab, update_tab, delete_tab = st.tabs(
    ["Create", "Deposit", "Withdraw", "Details", "Update", "Delete"]
)

with create_tab:
    with st.form("create_account_form", clear_on_submit=True):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0, max_value=120, step=1)
        email = st.text_input("Email")
        pin = st.text_input("4 digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Create account")

    if submitted:
        try:
            account = bank.create_account(name, age, email, pin)
            st.success(f"Account created successfully. Account No: {account['accountNo']}")
            show_account(account)
        except BankError as err:
            st.error(str(err))

with deposit_tab:
    with st.form("deposit_form", clear_on_submit=True):
        account_no = st.text_input("Account number", key="deposit_account")
        pin = st.text_input("PIN", type="password", max_chars=4, key="deposit_pin")
        amount = st.number_input("Amount", min_value=0.0, step=100.0, key="deposit_amount")
        submitted = st.form_submit_button("Deposit")

    if submitted:
        try:
            balance = bank.deposit_money(account_no, pin, amount)
            st.success(f"Deposit successful. New balance: {balance:.2f}")
        except BankError as err:
            st.error(str(err))

with withdraw_tab:
    with st.form("withdraw_form", clear_on_submit=True):
        account_no = st.text_input("Account number", key="withdraw_account")
        pin = st.text_input("PIN", type="password", max_chars=4, key="withdraw_pin")
        amount = st.number_input("Amount", min_value=0.0, step=100.0, key="withdraw_amount")
        submitted = st.form_submit_button("Withdraw")

    if submitted:
        try:
            balance = bank.withdraw_money(account_no, pin, amount)
            st.success(f"Withdrawal successful. New balance: {balance:.2f}")
        except BankError as err:
            st.error(str(err))

with details_tab:
    with st.form("details_form"):
        account_no = st.text_input("Account number", key="details_account")
        pin = st.text_input("PIN", type="password", max_chars=4, key="details_pin")
        submitted = st.form_submit_button("Show details")

    if submitted:
        try:
            account = bank.get_account_details(account_no, pin)
            show_account(account)
        except BankError as err:
            st.error(str(err))

with update_tab:
    with st.form("update_form"):
        account_no = st.text_input("Account number", key="update_account")
        pin = st.text_input("Current PIN", type="password", max_chars=4, key="update_pin")
        name = st.text_input("New name")
        email = st.text_input("New email")
        new_pin = st.text_input("New PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Update")

    if submitted:
        try:
            updated = bank.update_details(
                account_no,
                pin,
                name=name or None,
                email=email or None,
                new_pin=new_pin or None,
            )
            st.success("Account updated successfully.")
            show_account(updated)
        except BankError as err:
            st.error(str(err))

with delete_tab:
    with st.form("delete_form", clear_on_submit=True):
        account_no = st.text_input("Account number", key="delete_account")
        pin = st.text_input("PIN", type="password", max_chars=4, key="delete_pin")
        confirm = st.checkbox("I understand this will delete the account")
        submitted = st.form_submit_button("Delete account")

    if submitted:
        if not confirm:
            st.warning("Confirm account deletion first.")
        else:
            try:
                deleted = bank.delete_account(account_no, pin)
                st.success(f"Deleted account {deleted['accountNo']} for {deleted['name']}.")
            except BankError as err:
                st.error(str(err))
