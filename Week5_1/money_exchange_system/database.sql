CREATE TABLE Customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT,
    phone TEXT
);

CREATE TABLE Currency (
    currency_id INTEGER PRIMARY KEY AUTOINCREMENT,
    currency_code TEXT NOT NULL,
    currency_name TEXT NOT NULL,
    symbol TEXT
);

CREATE TABLE ExchangeRate (
    rate_id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_currency_id INTEGER,
    to_currency_id INTEGER,
    rate REAL NOT NULL,
    effective_date TEXT,
    FOREIGN KEY (from_currency_id) REFERENCES Currency(currency_id),
    FOREIGN KEY (to_currency_id) REFERENCES Currency(currency_id)
);

CREATE TABLE ExchangeTransaction (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    rate_id INTEGER,
    amount REAL NOT NULL,
    transaction_date TEXT,
    FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY (rate_id) REFERENCES ExchangeRate(rate_id)
);