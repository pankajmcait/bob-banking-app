# Banking Web Application — Step-by-Step Implementation Guide

> **Reference:** This guide follows the phases and modules defined in [`IMPLEMENTATION_PLAN.md`](IMPLEMENTATION_PLAN.md).
> All instructions are written in plain English describing **what to do and why** — not raw code.

---

## Table of Contents

1. [Environment Setup](#1-environment-setup)
2. [Backend Implementation](#2-backend-implementation)
3. [Frontend Implementation](#3-frontend-implementation)
4. [Integration Steps](#4-integration-steps)
5. [Validation Rules](#5-validation-rules)
6. [Testing](#6-testing)
7. [Deployment](#7-deployment)

---

## 1. Environment Setup

### 1.1 Prerequisites

- **Python 3.x** — verify with `python --version`.
- **pip** — verify with `pip --version`.
- A code editor and a terminal.

### 1.2 Create the Project Folder Structure

```
banking-workshop/
├── FRONTEND/
│   ├── templates/
│   └── static/
└── BACKEND/
```

### 1.3 Create a Python Virtual Environment

- Navigate into `BACKEND/` and create `venv`.
- Activate: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux).

### 1.4 Declare and Install Dependencies

- Create `BACKEND/requirements.txt` with `Flask` and `pytest`.
- Run `pip install -r requirements.txt`.

### 1.5 Verify the Setup

- Run `python BACKEND/app.py` and confirm `http://127.0.0.1:5000` responds.

---

## 2. Backend Implementation

### 2.1 Application Entry Point — `app.py`

- Create Flask app with `template_folder` → `FRONTEND/templates/` and `static_folder` → `FRONTEND/static/`.
- Set `SECRET_KEY`. Call `init_db()` at startup.

### 2.2 Database Layer — `models.py`

- `get_db_connection()` — opens `banking.db`, sets `row_factory = sqlite3.Row`.
- `init_db()` — creates tables; seeds `john_doe` (balance 1000.00, password `password123`).
- `get_customer_by_username(username)` — SELECT by username.
- `get_customer_by_id(customer_id)` — SELECT by id.
- `update_balance(customer_id, new_balance)` — UPDATE balance.
- `record_transaction(customer_id, type, amount)` — INSERT into transactions.

### 2.3 Authentication Helpers — `auth.py`

- `hash_password(plain)` — wraps `generate_password_hash`.
- `check_password(stored_hash, plain)` — wraps `check_password_hash`.
- `login_required` decorator — redirects to `/login` if not authenticated.

### 2.4 Routes

| Route | Method | Behaviour |
|---|---|---|
| `/` | GET | Redirect to `/dashboard` or `/login` |
| `/login` | GET/POST | Show form / validate credentials |
| `/logout` | GET | Clear session; redirect to `/login` |
| `/dashboard` | GET | Show balance |
| `/deposit` | GET/POST | Show form / process deposit |
| `/withdraw` | GET/POST | Show form / process withdrawal |

---

## 3. Frontend Implementation

### 3.1 `base.html` — shared layout, Bootstrap 5 CDN, dark navbar, flash messages.
### 3.2 `login.html` — centered card, username/password form, error display.
### 3.3 `dashboard.html` — welcome heading, balance card, Deposit/Withdraw buttons.
### 3.4 `deposit.html` — balance display, amount input, Deposit button, Back link.
### 3.5 `withdraw.html` — balance display, amount input, Withdraw button, Back link.

---

## 4. Integration Steps

- Set `template_folder` and `static_folder` on the Flask constructor.
- Use `request.form.get('field_name')` to read submitted values.
- Use `flash('message', 'category')` + redirect for POST-redirect-GET.
- Use `url_for('route_name')` — never hardcode paths.

---

## 5. Validation Rules

### 5.1 Login
Username not empty → password not empty → credentials valid.

### 5.2 Deposit
Amount not empty → numeric → > 0.

### 5.3 Withdrawal
Amount not empty → numeric → > 0 → ≤ current balance (fresh DB read).

---

## 6. Testing

### 6.1 Unit Tests (`test_auth.py`)
- `hash_password` returns non-plain-text string.
- `check_password` returns `True` / `False` correctly.

### 6.2 Integration Tests (`test_integration.py`)
All 10 scenarios: GET/POST login, dashboard protection, deposit, withdrawal, logout.

### 6.3 Manual Testing Checklist
- [ ] `/` redirects correctly
- [ ] Login/logout flows
- [ ] Deposit and withdrawal with valid and invalid inputs
- [ ] Balance updates correctly

---

## 7. Deployment

### 7.1 Running Locally

```bash
python BACKEND/app.py
# Visit http://127.0.0.1:5000
```

### 7.2 Production Considerations

| Concern | Requirement |
|---|---|
| Web server | Gunicorn / Waitress |
| Secret key | Environment variable |
| Debug mode | Disabled |
| HTTPS | TLS at reverse proxy |

---

*For the actual code, refer to the source files in `BACKEND/` and `FRONTEND/`.*
