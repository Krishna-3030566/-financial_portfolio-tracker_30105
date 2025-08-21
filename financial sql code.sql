-- Table for storing user's financial accounts
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    account_name VARCHAR(255) NOT NULL,
    account_type VARCHAR(50) NOT NULL
);

-- Table for tracking individual assets (stocks, bonds, etc.)
CREATE TABLE assets (
    asset_id SERIAL PRIMARY KEY,
    ticker VARCHAR(10) NOT NULL,
    asset_name VARCHAR(255),
    asset_class VARCHAR(100),
    account_id INT REFERENCES accounts(account_id) ON DELETE CASCADE
);

-- Table for logging transactions
CREATE TABLE transactions (
    transaction_id SERIAL PRIMARY KEY,
    asset_id INT REFERENCES assets(asset_id) ON DELETE CASCADE,
    transaction_type VARCHAR(50) NOT NULL, -- e.g., 'BUY', 'SELL', 'DIVIDEND'
    transaction_date DATE NOT NULL,
    shares_quantity DECIMAL(18, 8) NOT NULL,
    cost_basis DECIMAL(18, 2)
);

-- Table for storing historical market data (to track performance)
CREATE TABLE market_data (
    market_data_id SERIAL PRIMARY KEY,
    asset_id INT REFERENCES assets(asset_id) ON DELETE CASCADE,
    data_date DATE NOT NULL,
    closing_price DECIMAL(18, 2) NOT NULL
);