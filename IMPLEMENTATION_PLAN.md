# Banking Web Application — Implementation Plan

---

## 1. Solution Overview

### Objective

Build a lightweight, browser-based banking web application that allows individual customers to securely log in, view their account balance, and perform basic financial transactions (deposit and withdrawal) through a clean, responsive user interface.

### Scope

| In Scope | Out of Scope |
|---|---|
| Customer login and logout | Multi-user admin portal |
| View account balance (dashboard) | Inter-account transfers |
| Deposit funds | Interest calculation |
| Withdraw funds | Mobile native app |
| Session-based authentication | Third-party payment integrations |
| Local SQLite data persistence | Production hardening / cloud deployment |

### Functional Requirements

1. A customer must be able to log in using a username and password.
2. After login, the customer must be redirected to a personal dashboard.
3. The dashboard must display the customer's current account balance.
4. The customer must be able to deposit a positive monetary amount.
5. The customer must be able to withdraw a monetary amount up to the available balance.
6. The customer must be able to log out, which terminates the active session.
7. Unauthenticated users must be redirected to the login page.

### Non-Functional Requirements

| Category | Requirement |
|---|---|
| **Usability** | Responsive UI using Bootstrap; works on desktop and mobile browsers. |
| **Security** | Passwords stored as hashed values; server-side session management. |
| **Reliability** | All transactions validated server-side before persistence. |
| **Maintainability** | Clear separation between frontend and backend code. |
| **Portability** | SQLite requires no external database service; runs locally out of the box. |

---

## 2. High-Level Architecture

```
[ Browser ]
    │  HTTP Request
    ▼
[ Flask Backend  —  BACKEND/ ]
    │  SQL query via sqlite3
    ▼
[ SQLite Database  —  BACKEND/banking.db ]
```

---

## 3. Component Design

### Frontend Responsibilities (`FRONTEND/`)
- HTML page templates for: Login, Dashboard, Deposit, Withdraw.
- Bootstrap for layout, form styling, buttons, and responsive grid.
- No business logic — all validation is delegated to the backend.

### Backend Responsibilities (`BACKEND/`)
- Serve all HTTP routes and render HTML templates.
- Manage user sessions.
- Validate all incoming form data.
- Apply business rules.
- Perform all database reads and writes.
- Hash passwords on creation; verify hashed passwords on login.

---

## 4. Folder Structure

```
banking-workshop/
│
├── IMPLEMENTATION_PLAN.md
├── FRONTEND/
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── deposit.html
│   │   └── withdraw.html
│   └── static/
│       └── style.css
└── BACKEND/
    ├── app.py
    ├── models.py
    ├── auth.py
    ├── requirements.txt
    └── banking.db
```

---

## 5. Module Breakdown

### 5.1 Authentication Module
**Routes:** `/login` (GET/POST), `/logout` (GET)

### 5.2 Dashboard Module
**Routes:** `/dashboard` (GET)

### 5.3 Account Management Module
Shared by Dashboard, Deposit, and Withdraw modules.

### 5.4 Transactions Module
**Routes:** `/deposit` (GET/POST), `/withdraw` (GET/POST)

---

## 6. Implementation Roadmap

```
Phase 1 ──► Phase 2 ──► Phase 3 ──► Phase 4 ──► Phase 5
Project      Auth &       Dashboard   Transactions  Polish &
Setup        Login        Module      Module        Testing
```

---

*This document is a planning-level specification only.*
