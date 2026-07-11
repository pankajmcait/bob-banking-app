import sys
import os
import sqlite3
import pytest

# Make BACKEND/ importable
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import models  # imported before app so we can patch it


class _NoCloseConnection:
    """Thin proxy around sqlite3.Connection that makes close() a no-op.

    All model functions call conn.close() after each operation.  With an
    in-memory database the first close() would destroy it, so we intercept
    it here and let the fixture tear down the connection explicitly.
    """

    def __init__(self, conn):
        self._conn = conn

    def close(self):
        pass

    def __getattr__(self, name):
        return getattr(self._conn, name)


@pytest.fixture
def client(monkeypatch):
    """
    Set up a Flask test client backed by an in-memory SQLite database.
    Patches models.get_db_connection for the duration of each test.
    """
    mem_conn = sqlite3.connect(':memory:', check_same_thread=False)
    mem_conn.row_factory = sqlite3.Row

    proxy = _NoCloseConnection(mem_conn)

    monkeypatch.setattr(models, 'get_db_connection', lambda: proxy)

    models.init_db()

    import app as flask_app

    flask_app.app.config['TESTING'] = True
    flask_app.app.config['SECRET_KEY'] = 'test-secret'
    flask_app.app.config['WTF_CSRF_ENABLED'] = False

    with flask_app.app.test_client() as c:
        yield c

    mem_conn.close()


def login(client, username='john_doe', password='password123'):
    """Helper to perform a login POST."""
    return client.post(
        '/login',
        data={'username': username, 'password': password},
        follow_redirects=False,
    )


# ── Authentication tests ──────────────────────────────────────────────────────

def test_get_login_renders_form(client):
    """GET /login returns 200 and contains the login form."""
    rv = client.get('/login')
    assert rv.status_code == 200
    assert b'Log In' in rv.data


def test_post_login_correct_credentials_redirects(client):
    """POST /login with correct credentials redirects to /dashboard."""
    rv = login(client)
    assert rv.status_code == 302
    assert '/dashboard' in rv.headers['Location']


def test_post_login_wrong_password_shows_error(client):
    """POST /login with wrong password returns 200 with error text."""
    rv = client.post(
        '/login',
        data={'username': 'john_doe', 'password': 'wrongpass'},
        follow_redirects=False,
    )
    assert rv.status_code == 200
    assert b'Invalid username or password' in rv.data


def test_get_logout_clears_session_and_redirects(client):
    """GET /logout clears session and redirects to /login."""
    login(client)
    rv = client.get('/logout', follow_redirects=False)
    assert rv.status_code == 302
    assert '/login' in rv.headers['Location']


# ── Dashboard protection ──────────────────────────────────────────────────────

def test_get_dashboard_without_session_redirects(client):
    """GET /dashboard without login redirects to /login."""
    rv = client.get('/dashboard', follow_redirects=False)
    assert rv.status_code == 302
    assert '/login' in rv.headers['Location']


def test_get_dashboard_with_session_returns_200(client):
    """GET /dashboard after login returns 200 with balance."""
    login(client)
    rv = client.get('/dashboard', follow_redirects=False)
    assert rv.status_code == 200
    assert b'1000' in rv.data


# ── Deposit tests ─────────────────────────────────────────────────────────────

def test_post_deposit_valid_amount_redirects(client):
    """POST /deposit with valid amount redirects to /dashboard."""
    login(client)
    rv = client.post('/deposit', data={'amount': '200'}, follow_redirects=False)
    assert rv.status_code == 302
    assert '/dashboard' in rv.headers['Location']


def test_post_deposit_negative_amount_shows_error(client):
    """POST /deposit with negative amount returns 200 with error."""
    login(client)
    rv = client.post('/deposit', data={'amount': '-50'}, follow_redirects=False)
    assert rv.status_code == 200
    assert b'greater than zero' in rv.data


# ── Withdrawal tests ──────────────────────────────────────────────────────────

def test_post_withdraw_sufficient_funds_redirects(client):
    """POST /withdraw with sufficient funds redirects to /dashboard."""
    login(client)
    rv = client.post('/withdraw', data={'amount': '100'}, follow_redirects=False)
    assert rv.status_code == 302
    assert '/dashboard' in rv.headers['Location']


def test_post_withdraw_insufficient_funds_shows_error(client):
    """POST /withdraw exceeding balance returns 200 with 'Insufficient funds'."""
    login(client)
    rv = client.post('/withdraw', data={'amount': '99999'}, follow_redirects=False)
    assert rv.status_code == 200
    assert b'Insufficient funds' in rv.data
