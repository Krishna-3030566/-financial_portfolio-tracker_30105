import psycopg2

class FinancialPortfolioDB:
    def __init__(self, db_name="financial_portfolio", db_user="postgres", db_password="mysecretpassword", db_host="localhost", db_port="5432"):
        self.conn = self._get_db_connection(db_name, db_user, db_password, db_host, db_port)
        if self.conn:
            self.cursor = self.conn.cursor()

    def _get_db_connection(self, db_name, db_user, db_password, db_host, db_port):
        try:
            conn = psycopg2.connect(
                dbname="financial_portfolio",
                user="postgres",
                password="Kannan@123",
                host=db_host,
                port=db_port
            )
            return conn
        except psycopg2.Error as e:
            st.error(f"Error connecting to the database: {e}")
            return None

    def close(self):
        if self.conn:
            self.cursor.close()
            self.conn.close()

    # --- CRUD Operations for Accounts ---
    def create_account(self, account_name, account_type):
        query = "INSERT INTO accounts (account_name, account_type) VALUES (%s, %s);"
        self.cursor.execute(query, (account_name, account_type))
        self.conn.commit()

    def read_accounts(self):
        query = "SELECT account_id, account_name, account_type FROM accounts;"
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def update_account(self, account_id, new_name, new_type):
        query = "UPDATE accounts SET account_name = %s, account_type = %s WHERE account_id = %s;"
        self.cursor.execute(query, (new_name, new_type, account_id))
        self.conn.commit()

    def delete_account(self, account_id):
        query = "DELETE FROM accounts WHERE account_id = %s;"
        self.cursor.execute(query, (account_id,))
        self.conn.commit()

    # --- CRUD Operations for Assets ---
    def create_asset(self, ticker, asset_name, asset_class, account_id):
        query = "INSERT INTO assets (ticker, asset_name, asset_class, account_id) VALUES (%s, %s, %s, %s);"
        self.cursor.execute(query, (ticker, asset_name, asset_class, account_id))
        self.conn.commit()

    def read_assets(self, account_id=None):
        if account_id:
            query = "SELECT asset_id, ticker, asset_name, asset_class FROM assets WHERE account_id = %s;"
            self.cursor.execute(query, (account_id,))
        else:
            query = "SELECT a.asset_id, a.ticker, a.asset_name, a.asset_class, ac.account_name FROM assets a JOIN accounts ac ON a.account_id = ac.account_id;"
            self.cursor.execute(query)
        return self.cursor.fetchall()

    def update_asset(self, asset_id, new_ticker, new_name, new_class):
        query = "UPDATE assets SET ticker = %s, asset_name = %s, asset_class = %s WHERE asset_id = %s;"
        self.cursor.execute(query, (new_ticker, new_name, new_class, asset_id))
        self.conn.commit()

    def delete_asset(self, asset_id):
        query = "DELETE FROM assets WHERE asset_id = %s;"
        self.cursor.execute(query, (asset_id,))
        self.conn.commit()

    # --- CRUD Operations for Transactions ---
    def create_transaction(self, asset_id, transaction_type, transaction_date, shares_quantity, cost_basis):
        query = "INSERT INTO transactions (asset_id, transaction_type, transaction_date, shares_quantity, cost_basis) VALUES (%s, %s, %s, %s, %s);"
        self.cursor.execute(query, (asset_id, transaction_type, transaction_date, shares_quantity, cost_basis))
        self.conn.commit()

    def read_transactions(self, asset_id=None):
        if asset_id:
            query = "SELECT transaction_id, transaction_type, transaction_date, shares_quantity, cost_basis FROM transactions WHERE asset_id = %s ORDER BY transaction_date DESC;"
            self.cursor.execute(query, (asset_id,))
        else:
            query = "SELECT t.transaction_id, a.ticker, t.transaction_type, t.transaction_date, t.shares_quantity, t.cost_basis FROM transactions t JOIN assets a ON t.asset_id = a.asset_id ORDER BY t.transaction_date DESC;"
            self.cursor.execute(query)
        return self.cursor.fetchall()

    # --- Business Insights ---
    def get_insights(self):
        # Total number of unique assets
        query_count = "SELECT COUNT(DISTINCT ticker) FROM assets;"
        self.cursor.execute(query_count)
        total_unique_assets = self.cursor.fetchone()[0]

        # Total shares quantity bought
        query_sum_shares = "SELECT SUM(shares_quantity) FROM transactions WHERE transaction_type = 'BUY';"
        self.cursor.execute(query_sum_shares)
        total_shares_bought = self.cursor.fetchone()[0] or 0

        # Average cost basis for a 'BUY' transaction
        query_avg_cost = "SELECT AVG(cost_basis) FROM transactions WHERE transaction_type = 'BUY';"
        self.cursor.execute(query_avg_cost)
        avg_buy_cost = self.cursor.fetchone()[0] or 0

        # Max cost basis for a single transaction
        query_max_cost = "SELECT MAX(cost_basis) FROM transactions WHERE transaction_type IN ('BUY', 'SELL');"
        self.cursor.execute(query_max_cost)
        max_cost_basis = self.cursor.fetchone()[0] or 0
        
        # Min cost basis for a single transaction
        query_min_cost = "SELECT MIN(cost_basis) FROM transactions WHERE transaction_type IN ('BUY', 'SELL');"
        self.cursor.execute(query_min_cost)
        min_cost_basis = self.cursor.fetchone()[0] or 0

        return {
            "total_unique_assets": total_unique_assets,
            "total_shares_bought": total_shares_bought,
            "avg_buy_cost": avg_buy_cost,
            "max_cost_basis": max_cost_basis,
            "min_cost_basis": min_cost_basis,
        }