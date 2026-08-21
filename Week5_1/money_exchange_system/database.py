import sqlite3

def create_database():
    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT,
        phone TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Currency (
        currency_id INTEGER PRIMARY KEY AUTOINCREMENT,
        currency_code TEXT NOT NULL,
        currency_name TEXT NOT NULL,
        symbol TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ExchangeRate (
        rate_id INTEGER PRIMARY KEY AUTOINCREMENT,
        from_currency_id INTEGER,
        to_currency_id INTEGER,
        rate REAL NOT NULL,
        effective_date TEXT,
        FOREIGN KEY (from_currency_id) REFERENCES Currency(currency_id),
        FOREIGN KEY (to_currency_id) REFERENCES Currency(currency_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ExchangeTransaction (
        transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        rate_id INTEGER,
        amount REAL NOT NULL,
        transaction_date TEXT,
        FOREIGN KEY (customer_id) REFERENCES Customer(customer_id),
        FOREIGN KEY (rate_id) REFERENCES ExchangeRate(rate_id)
    )
    """)

    connection.commit()
    connection.close()

    print("Database created successfully")


create_database()