# Activity 5: Money Exchange Project

## Project Overview

This project is a simple **Money Exchange System** made using **Python, SQLite3 and OOP**.

The system allows a money exchange business to manage customers, currencies, exchange rates and exchange transactions.

---

## OOP Structure

The project uses separate classes for different parts of the system:

* **`customer.py`** – Adds and displays customers.
* **`currency.py`** – Adds and displays currencies.
* **`exchange_rate.py`** – Adds and displays exchange rates.
* **`transaction.py`** – Creates and displays exchange transactions.
* **`main.py`** – Main program that allows the user to interact with the system.

---

## ER Diagram

The system has four main entities:

* Customer
* Currency
* ExchangeRate
* ExchangeTransaction

The ER diagram shows the relationships between these entities.

The diagram is saved as:

`er_diagram.png`

---

## Database Tables

The database contains **4 tables**.

### 1. Customer

Stores customer information such as name, email and phone number.

### 2. Currency

Stores the currencies supported by the system, including their code, name and symbol.

### 3. ExchangeRate

Stores the exchange rate between two currencies and the date of the rate.

### 4. ExchangeTransaction

Stores each exchange made by a customer, including the amount and transaction date.

These tables are separated so that customer, currency and exchange rate information does not have to be repeated in every transaction.

---

## Table Relationships

* **Customer → ExchangeTransaction:** One customer can make many transactions.
* **Currency → ExchangeRate:** A currency can be used in many exchange rates.
* **ExchangeRate → ExchangeTransaction:** One exchange rate can be used for many transactions.

---

## How to Run the Project

### 1. Create the database

Open the terminal in the project folder and run:

```bash
python database.py
```

### 2. Add a customer

Run:

```bash
python customer.py
```

Enter the customer details when asked.

### 3. Add currencies

Run:

```bash
python currency.py
```

Enter the currency details when asked.

### 4. Add an exchange rate

Run:

```bash
python exchange_rate.py
```

Enter the currency IDs, exchange rate and date.

### 5. Run the main system

Run:

```bash
python main.py
```

Use the menu to view customers, currencies, exchange rates, make an exchange and view transactions.

---

## Project Files

```text
money_exchange_system/
│
├── README.md
├── main.py
├── database.py
├── customer.py
├── currency.py
├── exchange_rate.py
├── transaction.py
├── database.sql
├── er_diagram.png
└── money_exchange.db
```

## Conclusion

This project demonstrates the use of **Python OOP, SQLite3 and database relationships** to create a basic Money Exchange System.
