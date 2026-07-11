# SecureBank — Banking Web Application

A lightweight browser-based banking application built with Python Flask, Jinja2, Bootstrap 5, and SQLite.

## Features

- Secure login / logout with hashed passwords
- Dashboard showing current account balance
- Deposit funds (with server-side validation)
- Withdraw funds (with balance sufficiency check)
- Flash message feedback on every action

## Prerequisites

- Python 3.8 or higher
- pip (bundled with Python 3)

## Setup & Run

### 1. Install dependencies

From the project root (`banking-workshop/`), run:

```bash
pip install -r BACKEND/requirements.txt
```

### 2. Start the application

```bash
python BACKEND/app.py
```

The server starts at **http://127.0.0.1:5000**

### 3. Log in

| Field    | Value         |
|----------|---------------|
| Username | `john_doe`    |
| Password | `password123` |

## Project Structure

```
banking-workshop/
├── FRONTEND/
│   ├── templates/       # Jinja2 HTML templates
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── deposit.html
│   │   └── withdraw.html
│   └── static/
│       └── style.css
└── BACKEND/
    ├── app.py           # Flask routes and application entry point
    ├── models.py        # SQLite database access layer
    ├── auth.py          # Password hashing and login_required decorator
    ├── requirements.txt
    └── tests/
        ├── test_auth.py
        └── test_integration.py
```

## Running Tests

```bash
python -m pytest BACKEND/tests/ -v
```

## Security Notes

- Passwords are stored as Werkzeug bcrypt-style hashes — never plain text.
- Session cookies are signed with a secret key.
- All business logic validation happens server-side.
- For production: change `SECRET_KEY`, disable debug mode, and use a production WSGI server.
