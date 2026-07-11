# Banking Web Application — Implementation Plan

## Top-Level Overview

Build a full-stack, browser-based banking application using **Python Flask** (backend), **Jinja2 HTML templates with Bootstrap** (frontend), and **SQLite** (database). The app supports a single authenticated customer who can log in, view their balance, deposit funds, and withdraw funds.

The work is split into 7 sequential sub-tasks that map directly to the five implementation phases from `IMPLEMENTATION_PLAN.md` plus a testing sub-task and a final validation/run sub-task. Each sub-task produces a clean, runnable state before the next begins.

**Tech stack:** Python 3 · Flask · Werkzeug · SQLite3 · Jinja2 · Bootstrap 5 (CDN) · pytest

**Folder layout produced:**
```
banking-workshop/
├── FRONTEND/
│   ├── templates/   (base.html, login.html, dashboard.html, deposit.html, withdraw.html)
│   └── static/      (style.css)
└── BACKEND/
    ├── app.py
    ├── models.py
    ├── auth.py
    ├── requirements.txt
    └── tests/
        ├── test_auth.py
        └── test_integration.py
```
