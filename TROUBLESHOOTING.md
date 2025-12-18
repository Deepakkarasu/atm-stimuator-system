# 🔧 Troubleshooting Guide - "Card Not Found" Issue

## Problem: "Card Not Found in System"

This error occurs when you try to login with a card number that doesn't exist in the database.

---

## ✅ Solutions

### Solution 1: Use Demo Accounts (Easiest)
Demo accounts are pre-loaded when the server starts. Simply use these credentials:

| Card Number | PIN | Balance | Type |
|-------------|-----|---------|------|
| 4532015112830366 | 1234 | Rs. 50,000 | Savings |
| 5425233010103442 | 5678 | Rs. 75,000 | Checking |
| 6011111111111117 | 9012 | Rs. 100,000 | Savings |
| 3782822463100005 | 3456 | Rs. 60,000 | Checking |
| 4024007134432500 | 7890 | Rs. 85,000 | Savings |

**Steps:**
1. Go to http://localhost:5000/login
2. Enter card number: **4532015112830366**
3. Enter PIN: **1234**
4. Click Login
5. ✅ You should now be in the dashboard

---

### Solution 2: Create Your Own Account (Registration)

**Steps:**
1. Go to http://localhost:5000/signup
2. Fill in the registration form:
   - **Full Name**: Enter any name (e.g., John Doe)
   - **Card Number**: Enter 16 random digits (e.g., 1234567890123456)
   - **Account Type**: Select "Savings" or "Checking"
   - **Initial Balance**: Enter amount ≥ Rs. 1,000 (e.g., 10000)
   - **PIN**: Enter 4 digits (e.g., 1234)
   - **Confirm PIN**: Re-enter the same PIN
3. Click "Create Account"
4. ✅ See success message with your card number
5. Go to http://localhost:5000/login
6. Enter the **card number** and **PIN** you just created
7. ✅ Login successful

---

## ❌ Common Mistakes

### Mistake 1: Wrong Card Format
- ❌ Card with letters: ABC123XYZ
- ❌ Card with spaces: 1234 5678 9012 3456
- ❌ Card with less than 16 digits: 123456789
- ✅ Correct: **1234567890123456** (exactly 16 digits)

### Mistake 2: Wrong PIN Format
- ❌ PIN with letters: 12A4
- ❌ PIN with spaces: 12 34
- ❌ PIN with less than 4 digits: 123
- ✅ Correct: **1234** (exactly 4 digits)

### Mistake 3: Typos in Card Number
- Make sure you copy the exact card number from demo accounts
- Don't modify any digits
- Example: **4532015112830366** (copy exactly)

### Mistake 4: Database Not Initialized
- If you see errors, restart the server
- Delete `data/atm_database.db` and restart
- Demo accounts will be recreated automatically

---

## 🔍 How to Check If Your Card Was Created

### Method 1: Successful Signup Message
When you signup, you should see:
```
✅ Account created successfully!

Card: 1234567890123456
Balance: Rs. 10000

You can now login with your Card Number and PIN.
```

If you don't see this, the account **was not created**.

### Method 2: Try to Signup Again with Same Card
- If you get error: **"Card number already registered"** ✅ Your card exists
- If signup succeeds, the card didn't exist before ❌ Previous signup failed

### Method 3: Check Terminal Output
Look at the terminal running `python app.py`:
- You should see: `✅ Account created successfully: 1234567890123456`
- If you see an error, the account creation failed

---

## 🛠️ Step-by-Step Signup Process

### Step 1: Go to Signup Page
```
http://localhost:5000/signup
```

### Step 2: Enter Full Name
- Field: "Full Name"
- Example: John Doe
- Rules: Any text is fine

### Step 3: Enter Card Number
- Field: "Card Number (16 digits)"
- Example: 1234567890123456
- Rules: Must be exactly 16 digits (0-9 only)

### Step 4: Select Account Type
- Field: "Account Type"
- Options: Savings or Checking
- Pick either one

### Step 5: Enter Initial Balance
- Field: "Initial Balance"
- Example: 10000
- Rules: Minimum Rs. 1,000

### Step 6: Enter PIN
- Field: "Create PIN (4 digits)"
- Example: 1234
- Rules: Must be exactly 4 digits (0-9 only)

### Step 7: Confirm PIN
- Field: "Confirm PIN (4 digits)"
- Example: 1234
- Rules: Must match the PIN you just entered

### Step 8: Submit
- Click: "Create Account" button
- Wait: Page will show success or error

---

## ✅ Verification Checklist

After signup, verify your account works:

- [ ] See success message on signup page
- [ ] Terminal shows: "✅ Account created successfully: [your card]"
- [ ] Go to login page: http://localhost:5000/login
- [ ] Enter card number and PIN
- [ ] Click Login
- [ ] See dashboard with balance displayed
- [ ] Can perform transactions (balance, withdraw, etc.)

---

## 🆘 If Still Getting "Card Not Found"

### Check 1: Is Server Running?
```
Look for: "Running on http://localhost:5000"
```

### Check 2: Did Signup Show Success?
```
Look for: "✅ Account created successfully!"
```

### Check 3: Did You Use Correct Card?
- Copy the exact card from success message
- Don't modify any digits
- Paste into login form

### Check 4: Is Database File Intact?
```
Check: C:\Users\DELL\OneDrive\Desktop\atm\data\atm_database.db exists
```

### Check 5: Try Demo Account First
- Forget your custom account for now
- Use: **4532015112830366** with PIN **1234**
- If this works, your system is fine
- If this also fails, restart server

---

## 🔄 Restart Server (Full Reset)

If nothing works, do a complete restart:

1. **Stop the server** - Close terminal or press Ctrl+C
2. **Delete database** - Delete file: `data/atm_database.db`
3. **Start fresh** - Run: `python app.py`
4. **Wait** - See "✅ Sample accounts created!"
5. **Try demo account** - Login with 4532015112830366 / 1234

---

## 📝 Example: Complete Signup Walkthrough

### Signup Form Fields
```
Full Name:          Prakash Kumar
Card Number:        9876543210987654
Account Type:       Savings (dropdown)
Initial Balance:    25000
PIN:                5678
Confirm PIN:        5678
```

### After Clicking "Create Account"
```
✅ Account created successfully!

Card: 9876543210987654
Balance: Rs. 25000

You can now login with your Card Number and PIN.
```

### Login with New Account
```
Card Number:  9876543210987654
PIN:          5678
Click:        Login
```

### You're In!
```
Dashboard loads with:
- Balance: Rs. 25000.00
- Account Type: Savings
- Menu with 16 operations
```

---

## 🎯 Summary

| What | Where | What To Do |
|------|-------|-----------|
| **Demo Login** | http://localhost:5000/login | Use: 4532015112830366 / 1234 |
| **Create Account** | http://localhost:5000/signup | Fill form, click Create |
| **Test Card** | After signup | Copy card from success message |
| **Login New Card** | http://localhost:5000/login | Paste card, enter PIN |
| **Restart Server** | Terminal | Kill Python, delete DB, restart |

---

## ✨ You're Ready!

Once you complete signup or use demo account, you have access to:
- ✅ Balance Inquiry
- ✅ Cash Withdrawal
- ✅ Cash Deposit
- ✅ PIN Change
- ✅ Mini Statement
- ✅ Money Transfer
- ✅ Quick Cash
- ✅ Statistics
- ✅ Bill Payment
- ✅ Mobile Recharge
- ✅ Loan Calculator
- ✅ Interest Calculator
- ✅ Full Statement
- ✅ Security Settings
- ✅ Transaction Alerts
- ✅ Logout

**Enjoy the ATM System! 🎉**
