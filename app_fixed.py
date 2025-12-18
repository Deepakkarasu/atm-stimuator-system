"""
Fixed Flask Web Application for ATM Simulator System
"""

import sys
import os
from flask import Flask, render_template, request, session, jsonify, redirect, url_for
from datetime import datetime
import uuid

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from database_manager import DatabaseManager
from atm_system import ATMSystem
from account import SavingsAccount, CheckingAccount
from security import SecurityManager

# Create Flask app with correct paths
app = Flask(__name__)
app.secret_key = 'atm_simulator_secret_key_2024'

# Initialize database and ATM system
db_manager = DatabaseManager()
atm_system = ATMSystem(db_manager)

# Initialize sample data
def init_sample_data():
    """Initialize sample data if not exists"""
    try:
        accounts = db_manager.get_all_accounts()
        if not accounts:
            print("📝 Creating sample accounts...")
            sample_accounts = [
                ("4532015112830366", "John Doe", 50000, "1234", "Savings"),
                ("5425233010103442", "Jane Smith", 75000, "5678", "Checking"),
                ("6011111111111117", "Robert Johnson", 100000, "9012", "Savings"),
                ("3782822463100005", "Emily Brown", 60000, "3456", "Checking"),
                ("4024007134432500", "Michael Wilson", 85000, "7890", "Savings"),
            ]
            
            for card, name, balance, pin, acc_type in sample_accounts:
                account_id = str(uuid.uuid4())
                pin_hash, pin_salt = SecurityManager.hash_pin(pin)
                
                if acc_type == "Savings":
                    account = SavingsAccount(account_id, card, name, balance, pin_hash, pin_salt)
                else:
                    account = CheckingAccount(account_id, card, name, balance, pin_hash, pin_salt)
                
                db_manager.create_account(account)
            
            print("✅ Sample accounts created!")
    except Exception as e:
        print(f"⚠️  Sample data error: {e}")

init_sample_data()

# Routes
@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    try:
        return render_template('index.html')
    except Exception as e:
        return f"<h1>Error loading page</h1><p>{str(e)}</p>"

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login page"""
    if request.method == 'POST':
        card_number = request.form.get('card_number', '').strip()
        pin = request.form.get('pin', '').strip()
        
        try:
            success, message = atm_system.authenticate(card_number, pin)
            
            if success:
                session['user_id'] = atm_system.current_account.account_id
                session['card_number'] = card_number
                session['account_holder'] = atm_system.current_account.account_holder
                session['login_time'] = datetime.now().isoformat()
                return redirect(url_for('dashboard'))
            else:
                return render_template('login.html', error=message)
        except Exception as e:
            return render_template('login.html', error=f"Login error: {str(e)}")
    
    try:
        return render_template('login.html')
    except Exception as e:
        return f"<h1>Error loading login page</h1><p>{str(e)}</p>"

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    try:
        login_time = datetime.fromisoformat(session.get('login_time', datetime.now().isoformat()))
        if (datetime.now() - login_time).total_seconds() > 900:
            session.clear()
            return redirect(url_for('login_page'))
        
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if not account:
            session.clear()
            return redirect(url_for('login_page'))
        
        return render_template('dashboard.html', 
                             account_holder=session.get('account_holder'),
                             balance=account.balance,
                             card_number=SecurityManager.encrypt_card_number(card_number))
    except Exception as e:
        return f"<h1>Dashboard Error</h1><p>{str(e)}</p>"

@app.route('/api/balance')
def get_balance():
    """Get current balance"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if not account:
            return jsonify({'error': 'Account not found'}), 404
        
        return jsonify({
            'balance': account.balance,
            'account_holder': account.account_holder,
            'card_number': SecurityManager.encrypt_card_number(card_number),
            'account_type': account.account_type
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/withdraw', methods=['POST'])
def withdraw():
    """Withdraw cash"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        amount = float(request.json.get('amount', 0))
        card_number = session.get('card_number')
        
        success, message, transaction = atm_system.withdraw(amount)
        
        if success:
            account = db_manager.get_account(card_number)
            return jsonify({
                'success': True,
                'message': message,
                'new_balance': account.balance,
                'receipt': transaction.format_receipt() if transaction else ''
            })
        else:
            return jsonify({'success': False, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/deposit', methods=['POST'])
def deposit():
    """Deposit cash"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        amount = float(request.json.get('amount', 0))
        card_number = session.get('card_number')
        
        success, message, transaction = atm_system.deposit(amount)
        
        if success:
            account = db_manager.get_account(card_number)
            return jsonify({
                'success': True,
                'message': message,
                'new_balance': account.balance,
                'receipt': transaction.format_receipt() if transaction else ''
            })
        else:
            return jsonify({'success': False, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/change-pin', methods=['POST'])
def change_pin():
    """Change PIN"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        old_pin = request.json.get('old_pin', '')
        new_pin = request.json.get('new_pin', '')
        
        success, message = atm_system.change_pin(old_pin, new_pin)
        
        return jsonify({'success': success, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/mini-statement')
def mini_statement():
    """Get mini statement"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if not account:
            return jsonify({'error': 'Account not found'}), 404
        
        transactions = db_manager.get_transactions(account.account_id, 10)
        
        return jsonify({
            'transactions': transactions,
            'account_holder': account.account_holder,
            'card_number': SecurityManager.encrypt_card_number(card_number)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/logout')
def logout():
    """Logout"""
    try:
        if 'user_id' in session:
            atm_system.logout()
    except:
        pass
    
    session.clear()
    return redirect(url_for('login_page'))

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('error.html', error='Page not found'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('error.html', error='Server error'), 500

if __name__ == '__main__':
    print("\n" + "="*70)
    print("ATM SIMULATOR SYSTEM - WEB VERSION".center(70))
    print("="*70)
    print("\n✅ Starting Flask server...")
    print("📱 Open Chrome and go to: http://localhost:5000")
    print("🔐 Sample Account: Card 4532015112830366, PIN 1234")
    print("\nPress Ctrl+C to stop the server")
    print("\n" + "="*70 + "\n")
    
    try:
        app.run(debug=True, host='localhost', port=5000, use_reloader=False)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)
