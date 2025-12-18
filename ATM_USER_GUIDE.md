# ✅ ATM Simulator - Login & Operations Guide

## Server Status: ✅ RUNNING

**URL:** `http://localhost:5000`
**Port:** 5000
**Database:** Connected and initialized

---

## 🔐 Demo Login Accounts

### Account 1
- **Card Number:** `4532015112830366`
- **PIN:** `1234`
- **Balance:** Rs. 50,000
- **Type:** Savings

### Account 2
- **Card Number:** `5425233010103442`
- **PIN:** `5678`
- **Balance:** Rs. 75,000
- **Type:** Checking

### Account 3
- **Card Number:** `6011111111111117`
- **PIN:** `9012`
- **Balance:** Rs. 100,000
- **Type:** Savings

### Account 4
- **Card Number:** `3782822463100005`
- **PIN:** `3456`
- **Balance:** Rs. 60,000
- **Type:** Checking

### Account 5
- **Card Number:** `4024007134432500`
- **PIN:** `7890`
- **Balance:** Rs. 85,000
- **Type:** Savings

---

## 🚀 How to Use

### Step 1: Open Browser
```
Go to: http://localhost:5000
```

### Step 2: Click Login
```
You'll see the login page with demo account info
```

### Step 3: Enter Card Number and PIN
```
Example:
Card Number: 4532015112830366
PIN: 1234
Click "Login"
```

### Step 4: Dashboard Operations

After login, you can:

#### 💰 Check Balance
- Click "Check Balance" button
- See your current balance
- View account details

#### 💸 Withdraw Cash
- Enter amount (multiple of 100)
- Minimum: Rs. 100
- Maximum: Rs. 50,000
- Click "Withdraw"
- Get receipt

#### 💵 Deposit Cash
- Enter amount (multiple of 100)
- Minimum: Rs. 100
- Maximum: Rs. 100,000
- Click "Deposit"
- Get receipt

#### 🔐 Change PIN
- Enter current PIN
- Enter new PIN (4 digits)
- Confirm new PIN
- Click "Change PIN"

#### 📋 View Mini Statement
- See last 10 transactions
- Shows: Date, Type, Amount, Balance

#### 🚪 Logout
- Click "Logout"
- Return to login page

---

## 📊 Transaction Types

### Balance Inquiry
- Free operation
- Shows current balance
- No balance change

### Withdrawal
- Decreases balance
- Must have sufficient funds
- Amount must be multiple of 100
- Creates transaction record

### Deposit
- Increases balance
- No limit on deposits
- Amount must be multiple of 100
- Creates transaction record

### PIN Change
- Secure operation
- Old PIN must be correct
- New PIN must be 4 digits
- Records in audit log

### Mini Statement
- Shows transaction history
- Last 10 transactions
- Reverse chronological order

---

## 🔒 Security Features

### Login Security
- ✅ Card number validation (16 digits)
- ✅ PIN verification (4 digits)
- ✅ Account lockout after 3 failed attempts
- ✅ 30-minute lockout duration
- ✅ Failed attempt tracking

### Session Management
- ✅ Session timeout: 15 minutes
- ✅ Automatic logout on inactivity
- ✅ Secure session tokens

### Data Protection
- ✅ All PINs encrypted (SHA-256)
- ✅ Card numbers masked in display
- ✅ Transaction history logging
- ✅ Audit trail for all actions

---

## 📝 Sample Workflow

### Example 1: Check Balance and Withdraw

```
1. Go to http://localhost:5000
2. Click "Login to Your Account"
3. Enter:
   Card: 4532015112830366
   PIN: 1234
4. Click Login
5. Click "Check Balance" → See Rs. 50,000
6. Click "Withdraw" → Enter Rs. 5000 → Click Withdraw
7. See new balance: Rs. 45,000
8. Click Logout
```

### Example 2: Deposit and Check Statement

```
1. Login with card: 5425233010103442, PIN: 5678
2. Click "Deposit" → Enter Rs. 10000 → Click Deposit
3. New balance: Rs. 85,000
4. Click "Mini Statement" → See all transactions
5. Logout
```

### Example 3: Change PIN

```
1. Login with any demo account
2. Click "Change PIN"
3. Current PIN: (existing PIN)
4. New PIN: 5555
5. Confirm: 5555
6. Click "Change PIN"
7. Success message appears
8. Next login use new PIN
9. Logout
```

---

## ❌ Error Handling

### Invalid Card Number
```
Error: "Card not found in system"
Solution: Check card number is 16 digits
          Use one of the demo accounts
          Verify spelling
```

### Invalid PIN
```
Error: "Incorrect PIN. Attempts remaining: X"
Solution: Check PIN is 4 digits
          Try demo account PIN
          After 3 failures: account locked for 30 min
```

### Account Locked
```
Error: "Account locked. Try again in XX minutes"
Solution: Wait 30 minutes
          Try different account
          Account auto-unlocks
```

### Session Expired
```
Error: "Session expired. Please login again"
Solution: Login again
          Takes 15 minutes of inactivity to expire
```

### Insufficient Balance
```
Error: "Insufficient balance. Available: Rs. XXXX"
Solution: Reduce withdrawal amount
          Deposit more funds first
          Check balance first
```

### Invalid Amount
```
Error: "Invalid amount. Must be multiple of 100"
Solution: Enter amount in multiples of 100
          Min: Rs. 100, Max: Rs. 50,000
          Examples: 100, 500, 1000, 5000
```

---

## 🎯 Quick Tips

### Tip 1: Start with Demo
- Use first demo account for testing
- Familiar with all features

### Tip 2: Keep PIN Safe
- After changing PIN, remember it
- Can't recover lost PIN
- Must contact support

### Tip 3: Check Mini Statement
- View all your transactions
- Track spending
- Verify deposits

### Tip 4: Note Card Number
- Keep card number safe
- 16-digit number
- Starts with 4, 5, or 6

### Tip 5: Logout When Done
- Always logout when finished
- Prevents unauthorized access
- Clears session

---

## 📂 Database Location

```
c:\Users\DELL\OneDrive\Desktop\atm\data\atm_database.db
```

**What's Stored:**
- User accounts (cards, PINs, balances)
- Transaction history
- Security audit logs

---

## 🔧 System Information

### Technology
- **Framework:** Flask (Python)
- **Database:** SQLite3
- **Security:** SHA-256 encryption
- **Session:** 15-minute timeout
- **Lockout:** 30 minutes after 3 failures

### Files
- **Web Server:** `run_web.py`
- **Backend:** `src/atm_system.py`
- **Database:** `src/database_manager.py`
- **Security:** `src/security.py`
- **Templates:** `templates/login.html`, `dashboard.html`

---

## 🚀 Start Using Now!

1. **Open Browser:** `http://localhost:5000`
2. **Click Login**
3. **Enter Demo Credentials:**
   - Card: `4532015112830366`
   - PIN: `1234`
4. **Explore Features**
5. **Logout When Done**

Your ATM is ready to use! 🏦

---

## ✅ Verification Checklist

- [ ] Can access `http://localhost:5000`
- [ ] Can see login page
- [ ] Can login with demo account
- [ ] Dashboard loads after login
- [ ] Can check balance
- [ ] Can withdraw money
- [ ] Can deposit money
- [ ] Can change PIN
- [ ] Can view transactions
- [ ] Can logout successfully

All checked? **Your ATM is working perfectly!** ✅

---

**Status:** ✅ READY TO USE
**Last Updated:** November 21, 2025
**Support:** Check documentation files for detailed info
