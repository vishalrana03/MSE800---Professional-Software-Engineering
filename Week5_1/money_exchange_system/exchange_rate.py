import sqlite3


class ExchangeRate:

    def __init__(self, from_currency_id, to_currency_id, rate, effective_date):
        self.from_currency_id = from_currency_id
        self.to_currency_id = to_currency_id
        self.rate = rate
        self.effective_date = effective_date

    def add_exchange_rate(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO ExchangeRate
        (from_currency_id, to_currency_id, rate, effective_date)
        VALUES (?, ?, ?, ?)
        """, (
            self.from_currency_id,
            self.to_currency_id,
            self.rate,
            self.effective_date
        ))

        connection.commit()
        connection.close()

        print("Exchange rate added successfully")

    def show_exchange_rates(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("""
        SELECT ExchangeRate.rate,
               ExchangeRate.effective_date,
               Currency.currency_code
        FROM ExchangeRate
        JOIN Currency
        ON ExchangeRate.from_currency_id = Currency.currency_id
        """)

        rates = cursor.fetchall()

        connection.close()

        for rate in rates:
            print(rate)


# Adding an exchange rate

from_currency = int(input("Enter the ID of the currency you are exchanging from: "))
to_currency = int(input("Enter the ID of the currency you are exchanging to: "))
rate = float(input("Enter the exchange rate: "))
date = input("Enter the date: ")

rate1 = ExchangeRate(from_currency, to_currency, rate, date)

rate1.add_exchange_rate()

print("\nExchange Rates:")
rate1.show_exchange_rates()