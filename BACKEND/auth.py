from functools import wraps
from flask import session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash as _check


def hash_password(plain):
    return generate_password_hash(plain)


def check_password(stored_hash, plain):
    return _check(stored_hash, plain)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('customer_id'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated
