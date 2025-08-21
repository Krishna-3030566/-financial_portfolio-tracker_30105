import streamlit as st
import pandas as pd
from backend import FinancialPortfolioDB
from datetime import date

st.title("Personal Financial Portfolio Tracker")

db = FinancialPortfolioDB()

def show_accounts_crud():
    st.header("Account Management")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.subheader("Create")
        account_name = st.text_input("Account Name")
        account_type = st.selectbox("Account Type", ["Brokerage", "Retirement", "Savings"])
        if st.button("Add Account"):
            if account_name and account_type:
                db.create_account(account_name, account_type)
                st.success("Account added successfully!")
            else:
                st.error("Please fill in all fields.")

    with col2:
        st.subheader("Read")
        accounts = db.read_accounts()
        if accounts:
            df = pd.DataFrame(accounts, columns=["ID", "Name", "Type"])
            st.dataframe(df)

    with col3:
        st.subheader("Update")
        accounts_for_update = db.read_accounts()
        account_ids = [acc[0] for acc in accounts_for_update]
        selected_account_id = st.selectbox("Select Account ID to Update", account_ids)
        if selected_account_id:
            new_name = st.text_input("New Name", key=f"update_name_{selected_account_id}")
            new_type = st.selectbox("New Type", ["Brokerage", "Retirement", "Savings"], key=f"update_type_{selected_account_id}")
            if st.button("Update Account"):
                db.update_account(selected_account_id, new_name, new_type)
                st.success("Account updated successfully!")

    with col4:
        st.subheader("Delete")
        accounts_for_delete = db.read_accounts()
        account_ids_del = [acc[0] for acc in accounts_for_delete]
        selected_account_id_del = st.selectbox("Select Account ID to Delete", account_ids_del)
        if st.button("Delete Account"):
            db.delete_account(selected_account_id_del)
            st.success("Account deleted successfully!")

def show_assets_crud():
    st.header("Asset Management")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.subheader("Create")
        ticker = st.text_input("Ticker Symbol")
        asset_name = st.text_input("Asset Name")
        asset_class = st.text_input("Asset Class")
        accounts = db.read_accounts()
        account_options = {f"{acc[1]} ({acc[0]})": acc[0] for acc in accounts}
        selected_account_id = st.selectbox("Select Account", list(account_options.keys()))
        if st.button("Add Asset"):
            db.create_asset(ticker, asset_name, asset_class, account_options[selected_account_id])
            st.success("Asset added successfully!")

    with col2:
        st.subheader("Read")
        assets = db.read_assets()
        if assets:
            df = pd.DataFrame(assets, columns=["ID", "Ticker", "Name", "Class", "Account ID"])
            st.dataframe(df)

    with col3:
        st.subheader("Update")
        assets_for_update = db.read_assets()
        asset_ids = [asset[0] for asset in assets_for_update]
        selected_asset_id = st.selectbox("Select Asset ID to Update", asset_ids)
        if selected_asset_id:
            new_ticker = st.text_input("New Ticker", key=f"update_ticker_{selected_asset_id}")
            new_name = st.text_input("New Name", key=f"update_name_{selected_asset_id}")
            new_class = st.text_input("New Class", key=f"update_class_{selected_asset_id}")
            if st.button("Update Asset"):
                db.update_asset(selected_asset_id, new_ticker, new_name, new_class)
                st.success("Asset updated successfully!")

    with col4:
        st.subheader("Delete")
        assets_for_delete = db.read_assets()
        asset_ids_del = [asset[0] for asset in assets_for_delete]
        selected_asset_id_del = st.selectbox("Select Asset ID to Delete", asset_ids_del)
        if st.button("Delete Asset"):
            db.delete_asset(selected_asset_id_del)
            st.success("Asset deleted successfully!")

def show_transactions_crud():
    st.header("Transaction Management")
    st.subheader("Create Transaction")
    assets = db.read_assets()
    asset_options = {f"{asset[1]} ({asset[0]})": asset[0] for asset in assets}
    selected_asset_id = st.selectbox("Select Asset", list(asset_options.keys()))
    transaction_type = st.selectbox("Transaction Type", ["BUY", "SELL", "DIVIDEND"])
    transaction_date = st.date_input("Transaction Date", date.today())
    shares_quantity = st.number_input("Shares Quantity", min_value=0.01)
    cost_basis = st.number_input("Cost Basis", min_value=0.01)
    if st.button("Add Transaction"):
        db.create_transaction(asset_options[selected_asset_id], transaction_type, transaction_date, shares_quantity, cost_basis)
        st.success("Transaction added successfully!")

    st.subheader("Recent Transactions")
    transactions = db.read_transactions()
    if transactions:
        df = pd.DataFrame(transactions, columns=["ID", "Asset ID", "Type", "Date", "Shares", "Cost"])
        st.dataframe(df)

def show_insights():
    st.header("Business Insights")
    insights = db.get_insights()

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Unique Assets", insights['total_assets'])
    with col2:
        st.metric("Total Shares Bought", f"{insights['total_shares_bought']:,.2f}")
    with col3:
        st.metric("Average Cost per Share", f"${insights['avg_cost_per_share']:,.2f}")
    
    col4, col5 = st.columns(2)
    with col4:
        st.metric("Max Transaction Value", f"${insights['max_cost_basis']:,.2f}")
    with col5:
        st.metric("Min Transaction Value", f"${insights['min_cost_basis']:,.2f}")

    st.write("---")
    st.subheader("Portfolio Performance (Placeholder)")
    st.info("This section would show real-time performance, which requires integration with a market data API (e.g., Bloomberg Terminal or a free data provider).")


# Main App Layout
selected_page = st.sidebar.selectbox("Select a page", ["Accounts", "Assets", "Transactions", "Insights"])

if selected_page == "Accounts":
    show_accounts_crud()
elif selected_page == "Assets":
    show_assets_crud()
elif selected_page == "Transactions":
    show_transactions_crud()
elif selected_page == "Insights":
    show_insights()