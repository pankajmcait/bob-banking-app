import os
import sqlite3
from datetime import datetime, timezone

from werkzeug.security import generate_password_hash


def get_db_connection():
    db_path = os.path.join(os.path.dirname(__file__), 'banking.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        '''CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            name TEXT NOT NULL,
            balance REAL NOT NULL DEFAULT 0.0
        )'''
    )
    conn.execute(
        '''CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            created_at TEXT NOT NULL
        )'''
    )
    row = conn.execute('SELECT id FROM customers LIMIT 1').fetchone()
    if row is None:
        conn.execute(
            'INSERT INTO customers (username, password_hash, name, balance) VALUES (?, ?, ?, ?)',
            ('john_doe', generate_password_hash('password123'), 'John Doe', 1000.00),
        )
    conn.commit()
    conn.close()


def get_customer_by_username(username):
    conn = get_db_connection()
    customer = conn.execute(
        'SELECT * FROM customers WHERE username = ?', (username,)
    ).fetchone()
    conn.close()
    return customer


def get_customer_by_id(customer_id):
    conn = get_db_connection()
    customer = conn.execute(
        'SELECT * FROM customers WHERE id = ?', (customer_id,)
    ).fetchone()
    conn.close()
    return customer


def update_balance(customer_id, new_balance):
    conn = get_db_connection()
    conn.execute(
        'UPDATE customers SET balance = ? WHERE id = ?', (new_balance, customer_id)
    )
    conn.commit()
    conn.close()


def record_transaction(customer_id, transaction_type, amount):
    conn = get_db_connection()
    conn.execute(
        'INSERT INTO transactions (customer_id, type, amount, created_at) VALUES (?, ?, ?, ?)',
        (customer_id, transaction_type, amount, datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')),
    )
    conn.commit()
    conn.close()
