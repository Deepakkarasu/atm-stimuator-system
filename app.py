"""
Flask Web Application for ATM Simulator System
Provides web interface accessible via Chrome browser
"""

from flask import Flask, render_template, request, session, jsonify, redirect, url_for
from datetime import datetime, timedelta
import sys
import os
import uuid

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from database_manager import DatabaseManager
from atm_system import ATMSystem
from account import Account, SavingsAccount, CheckingAccount
from security import SecurityManager, EncryptionManager
from translations import get_all_translations, get_translation

app = Flask(__name__)
app.secret_key = 'atm_simulator_secret_key_2024'

# Language support
SUPPORTED_LANGUAGES = ['en', 'ta', 'hi']

@app.before_request
def set_language():
    """Set language for the current request"""
    if 'language' not in session:
        session['language'] = 'en'
    
    # Allow language override via URL parameter
    lang = request.args.get('lang')
    if lang and lang in SUPPORTED_LANGUAGES:
        session['language'] = lang

@app.context_processor
def inject_translations():
    """Inject translations into all templates"""
    language = session.get('language', 'en')
    translations = get_all_translations(language)
    return {
        'lang': language,
        'trans': translations,
        't': get_translation,
        'languages': SUPPORTED_LANGUAGES
    }

# Initialize database
db_manager = DatabaseManager()
atm_system = ATMSystem(db_manager)

# Initialize sample data on first run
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

# Initialize sample data
print("✅ All imports successful!")
print("✅ Database initialized!")
init_sample_data()

@app.route('/favicon.ico')
def favicon():
    """Handle favicon requests to prevent 404 errors"""
    return '', 204  # No Content response

@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login page"""
    if request.method == 'POST':
        card_number = request.form.get('card_number', '').strip()
        pin = request.form.get('pin', '').strip()
        
        success, message = atm_system.authenticate(card_number, pin)
        
        if success:
            session['user_id'] = atm_system.current_account.account_id
            session['card_number'] = card_number
            session['account_holder'] = atm_system.current_account.account_holder
            session['login_time'] = datetime.now().isoformat()
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error=message)
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup_page():
    """Sign up page"""
    if request.method == 'POST':
        account_holder = request.form.get('account_holder', '').strip()
        card_number = request.form.get('card_number', '').strip()
        account_type = request.form.get('account_type', '').strip()
        initial_balance = request.form.get('initial_balance', '')
        pin = request.form.get('pin', '').strip()
        confirm_pin = request.form.get('confirm_pin', '').strip()
        
        # Validation
        if not all([account_holder, card_number, account_type, initial_balance, pin, confirm_pin]):
            return render_template('signup.html', error='All fields are required')
        
        if len(card_number) != 16 or not card_number.isdigit():
            return render_template('signup.html', error='Card number must be 16 digits')
        
        if len(pin) != 4 or not pin.isdigit():
            return render_template('signup.html', error='PIN must be 4 digits')
        
        if pin != confirm_pin:
            return render_template('signup.html', error='PINs do not match')
        
        if account_type not in ['Savings', 'Checking']:
            return render_template('signup.html', error='Invalid account type')
        
        try:
            initial_balance = float(initial_balance)
            if initial_balance < 1000:
                return render_template('signup.html', error='Initial balance must be at least Rs. 1,000')
        except ValueError:
            return render_template('signup.html', error='Invalid balance amount')
        
        # Check if card already exists
        existing_account = db_manager.get_account(card_number)
        if existing_account:
            return render_template('signup.html', error='Card number already registered')
        
        # Create new account
        try:
            account_id = str(uuid.uuid4())
            pin_hash, pin_salt = SecurityManager.hash_pin(pin)
            
            if account_type == 'Savings':
                account = SavingsAccount(account_id, card_number, account_holder, initial_balance, pin_hash, pin_salt)
            else:
                account = CheckingAccount(account_id, card_number, account_holder, initial_balance, pin_hash, pin_salt)
            
            # Create account in database
            success = db_manager.create_account(account)
            
            if not success:
                return render_template('signup.html', error='Failed to create account in database. Please try again.')
            
            # Verify account was created by retrieving it
            verify_account = db_manager.get_account(card_number)
            if not verify_account:
                return render_template('signup.html', error='Account created but cannot be retrieved. Database error.')
            
            print(f"✅ Account created successfully: {card_number}")
            return render_template('signup.html', success=f'✅ Account created successfully!\n\nCard: {card_number}\nBalance: Rs. {initial_balance}\n\nYou can now login with your Card Number and PIN.')
        except Exception as e:
            print(f"❌ Error creating account: {str(e)}")
            return render_template('signup.html', error=f'Error creating account: {str(e)}')
    
    return render_template('signup.html')

@app.route('/api/transfer', methods=['POST'])
def transfer():
    """Transfer money to another account"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        recipient_card = request.json.get('recipient_card', '').strip()
        amount = float(request.json.get('amount', 0))
        
        # Validate recipient card exists
        recipient_account = db_manager.get_account(recipient_card)
        if not recipient_account:
            return jsonify({'success': False, 'message': 'Recipient card not found'}), 400
        
        # Get sender account
        card_number = session.get('card_number')
        sender_account = db_manager.get_account(card_number)
        
        # Validate amount
        if amount <= 0 or amount > sender_account.balance:
            return jsonify({'success': False, 'message': 'Invalid amount or insufficient balance'})
        
        # Perform transfer
        sender_account.balance -= amount
        recipient_account.balance += amount
        
        db_manager.update_account(sender_account)
        db_manager.update_account(recipient_account)
        
        # Log transactions
        from transaction import Transaction, TransactionType
        sender_txn = Transaction(
            sender_account.account_id,
            TransactionType.TRANSFER,
            amount=amount,
            balance_before=sender_account.balance + amount,
            balance_after=sender_account.balance,
            description=f"Transfer to {recipient_account.account_holder}"
        )
        sender_txn.mark_success()
        db_manager.log_transaction(sender_txn)
        
        return jsonify({
            'success': True,
            'message': f'Transfer of Rs. {amount} successful',
            'new_balance': sender_account.balance,
            'recipient': recipient_account.account_holder
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/quick-cash', methods=['POST'])
def quick_cash():
    """Quick cash withdrawal with preset amounts"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        amount = float(request.json.get('amount', 0))
        card_number = session.get('card_number')
        
        # Quick cash amounts: 500, 1000, 2000, 5000
        quick_amounts = [500, 1000, 2000, 5000]
        if amount not in quick_amounts:
            return jsonify({'success': False, 'message': 'Invalid quick cash amount'})
        
        success, message, transaction = atm_system.withdraw(amount)
        
        if success:
            account = db_manager.get_account(card_number)
            return jsonify({
                'success': True,
                'message': f'Quick cash dispensed: Rs. {amount}',
                'new_balance': account.balance
            })
        else:
            return jsonify({'success': False, 'message': message})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/statistics')
def get_statistics():
    """Get account statistics and analytics"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        # Get last 30 days summary
        summary = db_manager.get_transaction_summary(account.account_id, days=30)
        
        return jsonify({
            'total_transactions': summary.get('total_transactions', 0),
            'total_withdrawals': summary.get('total_withdrawals', 0),
            'total_deposits': summary.get('total_deposits', 0),
            'total_withdrawn': summary.get('total_withdrawal_amount', 0),
            'total_deposited': summary.get('total_deposit_amount', 0),
            'successful_transactions': summary.get('successful_transactions', 0),
            'failed_transactions': summary.get('failed_transactions', 0)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/dashboard')
def dashboard():
    """Dashboard page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    # Check session timeout
    login_time = datetime.fromisoformat(session.get('login_time', datetime.now().isoformat()))
    if (datetime.now() - login_time).total_seconds() > 900:  # 15 minutes
        session.clear()
        return redirect(url_for('login_page'))
    
    # Get current account
    card_number = session.get('card_number')
    account = db_manager.get_account(card_number)
    
    if not account:
        session.clear()
        return redirect(url_for('login_page'))
    
    return render_template('dashboard.html', 
                         account_holder=session.get('account_holder'),
                         balance=account.balance,
                         card_number=EncryptionManager.encrypt_card_number(card_number),
                         account_type=account.account_type)

# Separate pages for each feature
@app.route('/balance')
def balance_page():
    """Balance inquiry page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('balance.html')

@app.route('/withdraw')
def withdraw_page():
    """Withdraw page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('withdraw.html')

@app.route('/deposit')
def deposit_page():
    """Deposit page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('deposit.html')

@app.route('/transfer')
def transfer_page():
    """Transfer page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('transfer.html')

@app.route('/change-pin')
def change_pin_page():
    """Change PIN page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('change_pin.html')

@app.route('/mini-statement')
def mini_statement_page():
    """Mini statement page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('mini_statement.html')

@app.route('/quick-cash')
def quick_cash_page():
    """Quick cash page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('quick_cash.html')

@app.route('/statistics')
def statistics_page():
    """Statistics page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('statistics.html')

@app.route('/bill-payment')
def bill_payment_page():
    """Bill payment page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('bill_payment.html')

@app.route('/mobile-recharge')
def mobile_recharge_page():
    """Mobile recharge page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('mobile_recharge.html')

@app.route('/loan-calculator')
def loan_calculator_page():
    """Loan calculator page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('loan_calculator.html')

@app.route('/interest-calculator')
def interest_calculator_page():
    """Interest calculator page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('interest_calculator.html')

@app.route('/full-statement')
def full_statement_page():
    """Full statement page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('full_statement.html')

@app.route('/security-settings')
def security_settings_page():
    """Security settings page"""
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    return render_template('security_settings.html')


@app.route('/api/balance')
def get_balance():
    """Get current balance"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    card_number = session.get('card_number')
    account = db_manager.get_account(card_number)
    
    if not account:
        return jsonify({'error': 'Account not found'}), 404
    
    return jsonify({
        'balance': account.balance,
        'account_holder': account.account_holder,
        'card_number': EncryptionManager.encrypt_card_number(card_number),
        'account_type': account.account_type
    })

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
            # Update session account
            account = db_manager.get_account(card_number)
            return jsonify({
                'success': True,
                'message': message,
                'new_balance': account.balance,
                'receipt': transaction.format_receipt() if transaction else ''
            })
        else:
            return jsonify({
                'success': False,
                'message': message
            })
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
            return jsonify({
                'success': False,
                'message': message
            })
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
        
        return jsonify({
            'success': success,
            'message': message
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/mini-statement')
def mini_statement():
    """Get mini statement"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    card_number = session.get('card_number')
    account = db_manager.get_account(card_number)
    
    if not account:
        return jsonify({'error': 'Account not found'}), 404
    
    transactions = db_manager.get_transactions(account.account_id, 10)
    
    return jsonify({
        'transactions': transactions,
        'account_holder': account.account_holder,
        'card_number': EncryptionManager.encrypt_card_number(card_number)
    })

@app.route('/api/bill-payment', methods=['POST'])
def bill_payment():
    """Pay bills from account"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        biller_type = request.json.get('biller_type', '')
        amount = float(request.json.get('amount', 0))
        
        valid_billers = ['Electricity', 'Water', 'Gas', 'Internet', 'Phone', 'Loan']
        if biller_type not in valid_billers:
            return jsonify({'success': False, 'message': 'Invalid biller type'}), 400
        
        if amount <= 0 or amount > 100000:
            return jsonify({'success': False, 'message': 'Invalid amount'}), 400
        
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if account.balance < amount:
            return jsonify({'success': False, 'message': 'Insufficient balance'}), 400
        
        account.balance -= amount
        db_manager.update_account(account)
        
        from transaction import Transaction
        txn = Transaction(
            transaction_id=f"BILL{uuid.uuid4().hex[:10].upper()}",
            transaction_type='BILL_PAYMENT',
            amount=amount,
            balance_before=account.balance + amount,
            balance_after=account.balance,
            description=f"{biller_type} Bill Payment"
        )
        db_manager.log_transaction(account.account_id, txn)
        
        return jsonify({
            'success': True,
            'message': f'{biller_type} bill of Rs. {amount} paid successfully',
            'new_balance': account.balance,
            'receipt_id': txn.transaction_id,
            'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    except ValueError:
        return jsonify({'error': 'Invalid amount'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/mobile-recharge', methods=['POST'])
def mobile_recharge():
    """Mobile recharge service"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        phone_number = request.json.get('phone_number', '').strip()
        amount = float(request.json.get('amount', 0))
        
        if not phone_number or len(phone_number) < 10:
            return jsonify({'success': False, 'message': 'Invalid phone number'}), 400
        
        if amount not in [99, 199, 299, 399, 499, 599, 799, 999]:
            return jsonify({'success': False, 'message': 'Invalid recharge amount'}), 400
        
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if account.balance < amount:
            return jsonify({'success': False, 'message': 'Insufficient balance'}), 400
        
        account.balance -= amount
        db_manager.update_account(account)
        
        from transaction import Transaction
        txn = Transaction(
            transaction_id=f"RECHARGE{uuid.uuid4().hex[:8].upper()}",
            transaction_type='MOBILE_RECHARGE',
            amount=amount,
            balance_before=account.balance + amount,
            balance_after=account.balance,
            description=f"Mobile Recharge - {phone_number}"
        )
        db_manager.log_transaction(account.account_id, txn)
        
        return jsonify({
            'success': True,
            'message': f'Recharged Rs. {amount} to {phone_number}',
            'new_balance': account.balance,
            'phone': phone_number[-4:],
            'reference_id': txn.transaction_id
        })
    except ValueError:
        return jsonify({'error': 'Invalid amount'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/loan-calculator', methods=['POST'])
def loan_calculator():
    """Calculate loan eligibility and EMI"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        principal = float(request.json.get('principal', 0))
        rate = float(request.json.get('rate', 0))
        months = int(request.json.get('months', 12))
        
        if principal <= 0 or rate < 0 or months <= 0:
            return jsonify({'error': 'Invalid inputs'}), 400
        
        # EMI Calculation
        monthly_rate = rate / 100 / 12
        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
        
        total_amount = emi * months
        total_interest = total_amount - principal
        
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        max_loan = account.balance * 5  # Loan eligibility = 5x account balance
        
        return jsonify({
            'emi': round(emi, 2),
            'total_amount': round(total_amount, 2),
            'total_interest': round(total_interest, 2),
            'eligible_amount': round(max_loan, 2),
            'eligible': principal <= max_loan
        })
    except (ValueError, ZeroDivisionError):
        return jsonify({'error': 'Invalid inputs'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/interest-calculator', methods=['POST'])
def interest_calculator():
    """Calculate interest earned on savings"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        principal = float(request.json.get('principal', 0))
        rate = float(request.json.get('rate', 5.0))
        years = float(request.json.get('years', 1))
        
        if principal <= 0 or rate < 0 or years <= 0:
            return jsonify({'error': 'Invalid inputs'}), 400
        
        # Simple Interest
        simple_interest = (principal * rate * years) / 100
        simple_total = principal + simple_interest
        
        # Compound Interest (Annual)
        compound_interest = principal * ((1 + rate/100) ** years) - principal
        compound_total = principal + compound_interest
        
        # Compound Interest (Monthly)
        monthly_rate = rate / 100 / 12
        compound_monthly = principal * ((1 + monthly_rate) ** (years * 12)) - principal
        compound_monthly_total = principal + compound_monthly
        
        return jsonify({
            'simple_interest': round(simple_interest, 2),
            'simple_total': round(simple_total, 2),
            'compound_interest': round(compound_interest, 2),
            'compound_total': round(compound_total, 2),
            'compound_monthly_interest': round(compound_monthly, 2),
            'compound_monthly_total': round(compound_monthly_total, 2)
        })
    except (ValueError, ZeroDivisionError):
        return jsonify({'error': 'Invalid inputs'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/full-statement')
def full_statement():
    """Get full account statement"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    card_number = session.get('card_number')
    account = db_manager.get_account(card_number)
    
    if not account:
        return jsonify({'error': 'Account not found'}), 404
    
    transactions = db_manager.get_transactions(account.account_id, 1000)
    
    return jsonify({
        'account_holder': account.account_holder,
        'account_type': account.account_type,
        'card_number': EncryptionManager.encrypt_card_number(card_number),
        'current_balance': account.balance,
        'transactions': transactions,
        'generated_on': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    })

@app.route('/api/account-lock', methods=['POST'])
def account_lock():
    """Lock/Unlock account"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        action = request.json.get('action', 'lock')
        
        card_number = session.get('card_number')
        account = db_manager.get_account(card_number)
        
        if action == 'lock':
            account.is_locked = True
            message = 'Account locked successfully'
        else:
            account.is_locked = False
            message = 'Account unlocked successfully'
        
        db_manager.update_account(account)
        
        return jsonify({
            'success': True,
            'message': message,
            'status': 'LOCKED' if account.is_locked else 'ACTIVE'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/transaction-alerts', methods=['POST'])
def transaction_alerts():
    """Set transaction alerts"""
    if 'user_id' not in session:
        return jsonify({'error': 'Not logged in'}), 401
    
    try:
        alert_type = request.json.get('alert_type', 'email')
        threshold = float(request.json.get('threshold', 10000))
        
        return jsonify({
            'success': True,
            'message': f'Alert set for transactions above Rs. {threshold}',
            'alert_type': alert_type,
            'threshold': threshold
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/logout')
def logout():
    """Logout"""
    if 'user_id' in session:
        atm_system.logout()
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


@app.route('/set-language/<language>')
def set_language_route(language):
    """Set the user's preferred language"""
    if language in SUPPORTED_LANGUAGES:
        session['language'] = language
    
    # Redirect to referrer or home
    return redirect(request.referrer or url_for('index_page'))

@app.route('/api/set-language', methods=['POST'])
def set_language_api():
    """API endpoint to set language (for AJAX calls)"""
    try:
        language = request.json.get('language', 'en')
        if language in SUPPORTED_LANGUAGES:
            session['language'] = language
            return jsonify({
                'success': True,
                'language': language,
                'message': 'Language changed successfully'
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Unsupported language'
            }), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    print("\n" + "="*70)
    print("ATM SIMULATOR SYSTEM - WEB VERSION".center(70))
    print("="*70)
    print("\n✅ Starting Flask server...")
    print("📱 Open Chrome and go to: http://localhost:5000")
    print("🔐 Sample Account: Card 4532015112830366, PIN 1234")
    print("\n" + "="*70 + "\n")
    

    # Use 0.0.0.0 to make it accessible from other devices/host if needed
    # Disable reloader to prevent issues in some environments
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)

