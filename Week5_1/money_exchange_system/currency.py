import sqlite3


class Currency:

    def __init__(self, currency_code, currency_name, symbol):
        self.currency_code = currency_code
        self.currency_name = currency_name
        self.symbol = symbol

    def add_currency(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO Currency (currency_code, currency_name, symbol)
        VALUES (?, ?, ?)
        """, (self.currency_code, self.currency_name, self.symbol))

        connection.commit()
        connection.close()

        print("Currency added successfully")

    def show_currencies(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM Currency")

        currencies = cursor.fetchall()

        connection.close()

        for currency in currencies:
            print(currency)


# Adding currencies

code = input("Enter currency code: ")
name = input("Enter currency name: ")
symbol = input("Enter currency symbol: ")

currency1 = Currency(code, name, symbol)

currency1.add_currency()

print("\nAll Currencies:")
currency1.show_currencies()