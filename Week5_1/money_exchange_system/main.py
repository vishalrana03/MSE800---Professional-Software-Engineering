import sqlite3
from datetime import date


def show_customers():
    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM Customer")
    customers = cursor.fetchall()

    print("\n--- Customers ---")

    for customer in customers:
        print(customer)

    connection.close()


def show_currencies():
    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM Currency")
    currencies = cursor.fetchall()

    print("\n--- Currencies ---")

    for currency in currencies:
        print(currency)

    connection.close()


def show_exchange_rates():
    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT ExchangeRate.rate_id,
           Currency.currency_code,
           ExchangeRate.rate
    FROM ExchangeRate
    JOIN Currency
    ON ExchangeRate.from_currency_id = Currency.currency_id
    """)

    rates = cursor.fetchall()

    print("\n--- Exchange Rates ---")

    for rate in rates:
        print(rate)

    connection.close()


def make_exchange():

    customer_id = int(input("Enter customer ID: "))
    rate_id = int(input("Enter exchange rate ID: "))
    amount = float(input("Enter amount to exchange: "))

    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT rate
    FROM ExchangeRate
    WHERE rate_id = ?
    """, (rate_id,))

    result = cursor.fetchone()

    if result is None:
        print("Exchange rate not found")
        connection.close()
        return

    rate = result[0]

    converted_amount = amount * rate

    cursor.execute("""
    INSERT INTO ExchangeTransaction
    (customer_id, rate_id, amount, transaction_date)
    VALUES (?, ?, ?, ?)
    """, (
        customer_id,
        rate_id,
        amount,
        str(date.today())
    ))

    connection.commit()
    connection.close()

    print("\nExchange successful!")
    print("Amount:", amount)
    print("Exchange rate:", rate)
    print("Converted amount:", converted_amount)


def show_transactions():

    connection = sqlite3.connect("money_exchange.db")
    cursor = connection.cursor()

    cursor.execute("""
    SELECT ExchangeTransaction.transaction_id,
           Customer.full_name,
           ExchangeTransaction.amount,
           ExchangeTransaction.transaction_date
    FROM ExchangeTransaction
    JOIN Customer
    ON ExchangeTransaction.customer_id = Customer.customer_id
    """)

    transactions = cursor.fetchall()

    print("\n--- Transactions ---")

    for transaction in transactions:
        print(transaction)

    connection.close()


while True:

    print("\n==============================")
    print("      MONEY EXCHANGE SYSTEM")
    print("==============================")
    print("1. Show Customers")
    print("2. Show Currencies")
    print("3. Show Exchange Rates")
    print("4. Make Exchange")
    print("5. Show Transactions")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_customers()

    elif choice == "2":
        show_currencies()

    elif choice == "3":
        show_exchange_rates()

    elif choice == "4":
        make_exchange()

    elif choice == "5":
        show_transactions()

    elif choice == "6":
        print("Thank you for using Money Exchange System")
        break

    else:
        print("Invalid choice. Please try again.")