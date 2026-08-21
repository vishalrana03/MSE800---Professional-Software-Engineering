import sqlite3


class ExchangeTransaction:

    def __init__(self, customer_id, rate_id, amount, transaction_date):
        self.customer_id = customer_id
        self.rate_id = rate_id
        self.amount = amount
        self.transaction_date = transaction_date

    def make_transaction(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO ExchangeTransaction
        (customer_id, rate_id, amount, transaction_date)
        VALUES (?, ?, ?, ?)
        """, (
            self.customer_id,
            self.rate_id,
            self.amount,
            self.transaction_date
        ))

        connection.commit()
        connection.close()

        print("Transaction added successfully")

    def show_transactions(self):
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

        connection.close()

        for transaction in transactions:
            print(transaction)


# Making a transaction

customer_id = int(input("Enter customer ID: "))
rate_id = int(input("Enter exchange rate ID: "))
amount = float(input("Enter amount to exchange: "))
date = input("Enter transaction date: ")

transaction1 = ExchangeTransaction(
    customer_id,
    rate_id,
    amount,
    date
)

transaction1.make_transaction()

print("\nAll Transactions:")
transaction1.show_transactions()