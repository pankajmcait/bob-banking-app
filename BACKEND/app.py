import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import init_db, get_customer_by_username, get_customer_by_id, update_balance, record_transaction
from auth import hash_password, check_password, login_required

template_dir = os.path.join(os.path.dirname(__file__), '..', 'FRONTEND', 'templates')
static_dir = os.path.join(os.path.dirname(__file__), '..', 'FRONTEND', 'static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'

init_db()


@app.route('/')
def index():
    if session.get('customer_id'):
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('customer_id'):
        return redirect(url_for('dashboard'))
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if not username:
            error = 'Please enter your username.'
        elif not password:
            error = 'Please enter your password.'
        else:
            customer = get_customer_by_username(username)
            if customer is None or not check_password(customer['password_hash'], password):
                error = 'Invalid username or password.'
            else:
                session['customer_id'] = customer['id']
                flash('Welcome back, {}!'.format(customer['name']), 'success')
                return redirect(url_for('dashboard'))
    return render_template('login.html', error=error)


@app.route('/logout')
@login_required
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    customer_id = session.get('customer_id')
    customer = get_customer_by_id(customer_id)
    return render_template('dashboard.html', customer=customer)


@app.route('/deposit', methods=['GET', 'POST'])
@login_required
def deposit():
    customer_id = session.get('customer_id')
    customer = get_customer_by_id(customer_id)

    if request.method == 'POST':
        raw_amount = request.form.get('amount', '').strip()

        if not raw_amount:
            flash('Please enter an amount.', 'danger')
            return render_template('deposit.html', customer=customer)

        try:
            amount = float(raw_amount)
        except ValueError:
            flash('Amount must be a number.', 'danger')
            return render_template('deposit.html', customer=customer)

        if amount <= 0:
            flash('Amount must be greater than zero.', 'danger')
            return render_template('deposit.html', customer=customer)

        new_balance = customer['balance'] + amount
        update_balance(customer_id, new_balance)
        record_transaction(customer_id, 'deposit', amount)
        flash('Successfully deposited ${:.2f}. New balance: ${:.2f}'.format(amount, new_balance), 'success')
        return redirect(url_for('dashboard'))

    return render_template('deposit.html', customer=customer)


@app.route('/withdraw', methods=['GET', 'POST'])
@login_required
def withdraw():
    customer_id = session.get('customer_id')
    customer = get_customer_by_id(customer_id)

    if request.method == 'POST':
        raw_amount = request.form.get('amount', '').strip()

        if not raw_amount:
            flash('Please enter an amount.', 'danger')
            return render_template('withdraw.html', customer=customer)

        try:
            amount = float(raw_amount)
        except ValueError:
            flash('Amount must be a number.', 'danger')
            return render_template('withdraw.html', customer=customer)

        if amount <= 0:
            flash('Amount must be greater than zero.', 'danger')
            return render_template('withdraw.html', customer=customer)

        fresh_customer = get_customer_by_id(customer_id)
        if amount > fresh_customer['balance']:
            flash('Insufficient funds. Your current balance is ${:.2f}.'.format(fresh_customer['balance']), 'danger')
            return render_template('withdraw.html', customer=fresh_customer)

        new_balance = fresh_customer['balance'] - amount
        update_balance(customer_id, new_balance)
        record_transaction(customer_id, 'withdrawal', amount)
        flash('Successfully withdrew ${:.2f}. New balance: ${:.2f}'.format(amount, new_balance), 'success')
        return redirect(url_for('dashboard'))

    return render_template('withdraw.html', customer=customer)


if __name__ == '__main__':
    app.run(debug=True)
