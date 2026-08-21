import sqlite3


class Customer:

    def __init__(self, full_name, email, phone):
        self.full_name = full_name
        self.email = email
        self.phone = phone

    def add_customer(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO Customer (full_name, email, phone)
        VALUES (?, ?, ?)
        """, (self.full_name, self.email, self.phone))

        connection.commit()
        connection.close()

        print("Customer added successfully")


    def show_customers(self):
        connection = sqlite3.connect("money_exchange.db")
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM Customer")

        customers = cursor.fetchall()

        connection.close()

        for customer in customers:
            print(customer)


# Taking customer details from the user

name = input("Enter customer name: ")
email = input("Enter customer email: ")
phone = input("Enter customer phone: ")

customer1 = Customer(name, email, phone)

customer1.add_customer()

print("\nAll Customers:")
customer1.show_customers()