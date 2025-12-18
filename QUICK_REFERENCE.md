# 🚀 Quick Reference Guide

## Current Status: ✅ RUNNING

**Server URL:** `http://localhost:5000`
**Database:** Connected ✅
**Features:** Login + Signup + Dashboard ✅

---

## 🎯 Quick Access

### Home Page
```
http://localhost:5000
```

### Login Page
```
http://localhost:5000/login
```

### Signup Page
```
http://localhost:5000/signup
```

### Dashboard (after login)
```
http://localhost:5000/dashboard
```

---

## 👤 Demo Accounts (Pre-loaded)

### Account 1
- **Card:** `4532015112830366`
- **PIN:** `1234`
- **Balance:** Rs. 50,000

### Account 2
- **Card:** `5425233010103442`
- **PIN:** `5678`
- **Balance:** Rs. 75,000

### Account 3
- **Card:** `6011111111111117`
- **PIN:** `9012`
- **Balance:** Rs. 100,000

### Account 4
- **Card:** `3782822463100005`
- **PIN:** `3456`
- **Balance:** Rs. 60,000

### Account 5
- **Card:** `4024007134432500`
- **PIN:** `7890`
- **Balance:** Rs. 85,000

---

## 📝 How to Create New Account

### Step 1: Go to Signup
```
http://localhost:5000/signup
```

### Step 2: Fill Form
```
Email:           your.email@example.com
Full Name:       Your Name
Phone:           123-456-7890 (optional)
Password:        MyPassword123
Confirm Password: MyPassword123
```

### Step 3: Requirements
```
✅ Email must be valid format
✅ Name must be letters only, 2-100 characters
✅ Phone must be 10 digits (optional)
✅ Password MUST have:
   - At least 6 characters
   - At least 1 UPPERCASE letter
   - At least 1 lowercase letter
   - At least 1 number (0-9)
```

### Step 4: Get Card Number
After signup, you'll receive:
```
✅ Account created successfully!
Your card number: XXXXXXXXXXXX1234
Default PIN: 0000
```

### Step 5: Login
Use the card number and PIN `0000` to login

---

## 🔑 Valid Password Examples

### ✅ VALID
```
MyPassword1     (Uppercase, lowercase, number)
SecureBank99    (All requirements met)
Password2025    (All requirements met)
Java@1234       (All requirements met)
Admin123        (All requirements met)
```

### ❌ INVALID
```
password123     (No uppercase)
PASSWORD123     (No lowercase)
Password        (No number)
Pass            (Too short, no number)
123456          (No letters)
qwerty          (No uppercase, no number)
```

---

## 💳 Dashboard Features

After logging in, you can:

### 1. 💰 Check Balance
- Click "Check Balance"
- View current balance
- See account details

### 2. 💸 Withdraw Cash
- Enter amount (multiple of 100)
- Min: Rs. 100
- Max: Rs. 50,000
- Get receipt

### 3. 💵 Deposit Cash
- Enter amount (multiple of 100)
- Min: Rs. 100
- Max: Rs. 100,000
- Get receipt

### 4. 🔐 Change PIN
- Enter current PIN
- Enter new PIN
- Confirm new PIN
- Must be 4 digits

### 5. 📋 View Transactions
- See last 10 transactions
- Shows type, amount, balance
- Sorted by recent first

### 6. 🚪 Logout
- Click Logout
- Session cleared
- Redirected to login

---

## 🔒 Security Rules

### Account Lockout
```
After 3 failed login attempts:
❌ Account LOCKED for 30 minutes
⏱️ Wait time before retry
🔐 Security feature enabled
```

### Session Timeout
```
⏱️ 15 minutes of inactivity = logout
🔐 Automatic session termination
🚪 Requires login again
```

### Data Protection
```
🔐 Passwords: SHA-256 encrypted
🔐 PINs: SHA-256 encrypted
🔐 Card numbers: Masked display
🔐 No plaintext data stored
```

---

## 📱 Browser Access

### Recommended Browsers
- ✅ Chrome (Latest)
- ✅ Firefox (Latest)
- ✅ Edge (Latest)
- ✅ Safari (Latest)

### Required
- JavaScript enabled
- Cookies enabled
- 1024x768+ resolution

---

## 🆘 Troubleshooting

### Can't access http://localhost:5000
```
1. Check if server is running
2. Look for "Running on http://localhost:5000" in terminal
3. Check port 5000 is not blocked
4. Try http://127.0.0.1:5000 instead
```

### Signup fails with password error
```
1. Ensure password has UPPERCASE letter
2. Ensure password has lowercase letter  
3. Ensure password has at least 1 number
4. Ensure password is at least 6 characters
Example: MyPassword123 ✅
```

### Signup fails with email error
```
1. Use valid email format: user@domain.com
2. Check email is not already registered
3. Remove spaces from email
4. Use lowercase letters preferred
```

### Can't login with correct PIN
```
1. Check card number is 16 digits
2. Check PIN is 4 digits
3. Verify capitals/lowercase
4. Try demo account first
```

### Account locked after failed attempts
```
1. Wait 30 minutes
2. Try login again
3. Or use different account
4. Account auto-unlocks
```

### Lost your card number
```
After signup, card number shown in success message
If lost:
1. Try demo account
2. Contact support
3. Create new account
```

---

## 📊 Database Location

```
c:\Users\DELL\OneDrive\Desktop\atm\data\atm_database.db
```

### What's stored
- ✅ User accounts (from signup)
- ✅ ATM accounts (card numbers, PINs, balances)
- ✅ Transaction history
- ✅ Security audit log

---

## 📚 Documentation Files

### 1. LOGIN_SIGNUP_FEATURES.md
Complete feature overview and usage guide

### 2. TESTING_LOGIN_SIGNUP.md
Detailed testing guide with 12 test scenarios

### 3. DATABASE_CONNECTION.md
Database schema and connection details

### 4. IMPLEMENTATION_SUMMARY.md
Complete implementation summary

### 5. QUICK_REFERENCE.md (This file)
Quick access guide

---

## ⌨️ Keyboard Shortcuts

### Browser
```
F12         - Open Developer Tools
F5          - Refresh page
Ctrl+L      - Focus URL bar
Ctrl+Shift+C- Inspect element
```

### Login Form
```
Tab         - Next field
Enter       - Submit form
Ctrl+A      - Select all
```

---

## 🎓 Learning Path

### Beginner
1. Login with demo account
2. Explore dashboard features
3. Try balance check
4. Try withdrawal

### Intermediate
1. Create new account (signup)
2. Change PIN
3. Do multiple transactions
4. View transaction history

### Advanced
1. Check database files
2. Review source code
3. Study security features
4. Understand Flask routes

---

## 🔧 System Info

### Technology Stack
```
Language:    Python 3.8+
Framework:   Flask 2.3.3
Database:    SQLite3
Frontend:    HTML, CSS, JavaScript
Encryption:  SHA-256
```

### File Structure
```
atm/
├── app.py              (legacy CLI)
├── run_web.py          (main web server)
├── requirements.txt    (dependencies)
├── src/                (backend)
│   ├── account.py
│   ├── atm_system.py
│   ├── database_manager.py
│   ├── security.py
│   ├── transaction.py
│   └── main.py
├── templates/          (HTML pages)
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   └── error.html
├── static/             (CSS, JS, images)
│   └── style.css
├── data/               (database)
│   └── atm_database.db
└── tests/              (unit tests)
    ├── test_account.py
    └── test_security.py
```

---

## 🚀 Performance Tips

### Faster Loading
- Clear browser cache (Ctrl+Shift+Delete)
- Close other tabs
- Use wired internet if possible

### Better Experience
- Maximize browser window
- Enable JavaScript
- Use modern browser
- Enable cookies

---

## 💡 Pro Tips

### Tip 1: Try Demo First
Start with demo accounts to understand features

### Tip 2: Test All Features
Create an account and test each dashboard button

### Tip 3: Check Documentation
Refer to detailed docs for advanced features

### Tip 4: Note Card Number
Save your card number after signup (won't show again)

### Tip 5: Secure Password
Use strong password with uppercase, lowercase, numbers

---

## ✅ Checklist Before Using

- [ ] Server is running (`http://localhost:5000` loads)
- [ ] Can access login page
- [ ] Can access signup page
- [ ] Database exists (`data/atm_database.db`)
- [ ] Demo accounts visible on login page
- [ ] JavaScript is enabled
- [ ] Cookies are enabled

---

## 📞 Support Resources

### Files to Check
1. **Login issues?** → See database_connection.md
2. **Signup fails?** → See testing_login_signup.md
3. **Feature not working?** → See login_signup_features.md
4. **Code questions?** → See implementation_summary.md

### Terminal Errors
Check terminal output where Flask is running for error messages

### Browser Console
Press F12 → Console tab → Look for JavaScript errors

---

## 🎉 Ready to Go!

Your ATM system is fully operational!

```
✅ Server running on http://localhost:5000
✅ Database connected and operational
✅ Login working with demo accounts
✅ Signup ready for new users
✅ All features implemented
✅ Security enabled
✅ Documentation complete

🚀 Start using your ATM system now!
```

---

**Last Updated:** November 21, 2025
**Status:** Ready for Use ✅
**Support:** See documentation files
