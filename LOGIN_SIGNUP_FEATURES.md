# ✅ Enhanced ATM System - Login & Signup with Database

## Features Implemented

### 1. **User Registration (Signup)**
- ✅ Create new user accounts with email
- ✅ Full name validation (2-100 characters, letters only)
- ✅ Phone number validation (optional, 10 digits)
- ✅ Strong password requirements:
  - Minimum 6 characters
  - Must contain uppercase letters (A-Z)
  - Must contain lowercase letters (a-z)
  - Must contain numbers (0-9)
- ✅ Automatic card number generation with Luhn algorithm validation
- ✅ Default account creation with Rs. 10,000 balance
- ✅ Email uniqueness check (no duplicate registrations)

### 2. **Database Schema**
Enhanced SQLite database with new tables:

#### Users Table
```sql
- user_id (PRIMARY KEY)
- email (UNIQUE - prevents duplicate registrations)
- full_name
- phone (optional)
- password_hash (SHA-256 encrypted)
- password_salt (for security)
- is_verified (for future email verification)
- registration_date
- last_login (tracked for analytics)
```

#### Accounts Table (Enhanced)
```sql
- account_id
- user_id (FOREIGN KEY - links to users)
- card_number
- account_holder
- balance
- pin_hash & pin_salt
- account_type (Savings/Checking)
- is_locked (lockout protection)
- failed_attempts (security tracking)
- created_at & updated_at
```

### 3. **Security Features**
- ✅ SHA-256 password hashing with salt
- ✅ PIN encryption (4 digits)
- ✅ Account lockout after 3 failed attempts
- ✅ 30-minute lockout duration
- ✅ Input validation and sanitization
- ✅ SQL injection prevention
- ✅ Card number validation using Luhn algorithm

### 4. **API Endpoints**

#### Authentication
- `GET/POST /login` - Login with card number and PIN
- `GET/POST /signup` - Register new account
- `GET /logout` - Logout user

#### Account Operations
- `GET /dashboard` - User dashboard
- `GET /api/balance` - Get current balance
- `POST /api/withdraw` - Withdraw cash
- `POST /api/deposit` - Deposit cash
- `POST /api/change-pin` - Change PIN
- `GET /api/mini-statement` - View transactions

### 5. **Updated Templates**

#### signup.html (NEW)
- Email input with validation
- Full name input
- Phone number input (optional)
- Password input with requirements display
- Confirm password field
- Success/Error messages
- Link to login page

#### login.html (ENHANCED)
- Added link to signup page
- Improved error messaging
- Session management
- Demo account display

#### index.html (UPDATED)
- Added "Create New Account" button
- Links to signup page

## How to Use

### Register a New Account:
1. Go to `http://localhost:5000`
2. Click "📝 Create New Account"
3. Enter:
   - Email: (e.g., `john@example.com`)
   - Full Name: (e.g., `John Doe`)
   - Phone: (optional, e.g., `123-456-7890`)
   - Password: (Must have uppercase, lowercase, numbers, min 6 chars)
   - Confirm Password
4. Click "Create Account"
5. You'll receive a card number (save it!)
6. Go to `/login` and login with your card number and PIN `0000` (default)

### Login with Existing Account:
1. Card Number: `4532015112830366` (demo account)
2. PIN: `1234`

### Or use registration to create your own:
- Follow the registration steps above
- Default PIN is `0000` - change it immediately in the dashboard

## Database Files

- Database Location: `data/atm_database.db`
- Auto-created on first run
- Stores all user accounts and transactions

## Password Requirements Example

✅ **Valid Passwords:**
- `Password123`
- `MySecure99`
- `BankingApp2025`

❌ **Invalid Passwords:**
- `pass` (too short, no uppercase, no digits)
- `password123` (no uppercase)
- `PASSWORD123` (no lowercase)
- `Password` (no digits)

## File Changes Made

1. **src/database_manager.py**
   - Added users table schema
   - New methods: `create_user()`, `get_user_by_email()`, `user_exists()`, `update_user_login()`

2. **src/security.py**
   - Added `hash_password()` method
   - Added `verify_password()` method
   - Added `validate_password()` method with strength requirements

3. **run_web.py**
   - Added `/signup` route with validation
   - Enhanced database initialization
   - Added `generate_card_number()` function with Luhn algorithm

4. **templates/signup.html** (NEW)
   - Complete registration form

5. **templates/login.html** (UPDATED)
   - Added signup link

6. **templates/index.html** (UPDATED)
   - Added signup button

## Server Status

✅ **Running on:** `http://localhost:5000`
✅ **Debug Mode:** ON
✅ **Database:** Connected and initialized with new schema
✅ **Sample Accounts:** Pre-loaded for testing

## Next Steps (Optional Enhancements)

- Email verification system
- Password reset functionality
- User profile management
- Account linkage (multiple accounts per user)
- Transaction history export
- Mobile PIN pad for security
