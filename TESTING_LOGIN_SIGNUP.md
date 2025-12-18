# 🧪 Testing Guide - Login & Signup Features

## Quick Start Testing

### 1. Test Signup (Create New Account)

**Step 1:** Open browser and go to `http://localhost:5000/signup`

**Step 2:** Fill the form with:
- Email: `testuser@example.com`
- Full Name: `Test User`
- Phone: `123-456-7890` (optional)
- Password: `MyPassword123` (uppercase, lowercase, numbers)
- Confirm Password: `MyPassword123`

**Step 3:** Click "Create Account"

**Expected Result:**
```
✅ Account created successfully! 
Your card number: XXXXXXXXXXXX1234
Please contact support to set your PIN.
```

**Step 4:** Copy your card number

### 2. Test Login with New Account

**Step 1:** Click "Login here" link or go to `/login`

**Step 2:** Enter:
- Card Number: (the one generated from signup)
- PIN: `0000` (default for new accounts)

**Step 3:** Click Login

**Expected Result:**
```
✅ Login Successful
Dashboard loads with your account details
```

### 3. Test Login with Demo Accounts

**Account 1:**
- Card Number: `4532015112830366`
- PIN: `1234`
- Balance: Rs. 50,000

**Account 2:**
- Card Number: `5425233010103442`
- PIN: `5678`
- Balance: Rs. 75,000

**Account 3:**
- Card Number: `6011111111111117`
- PIN: `9012`
- Balance: Rs. 100,000

### 4. Test Password Validation

**Test Cases:**

| Password | Expected | Reason |
|----------|----------|--------|
| `pass` | ❌ REJECT | Too short, missing uppercase/digits |
| `PASSWORD123` | ❌ REJECT | No lowercase letters |
| `password123` | ❌ REJECT | No uppercase letters |
| `Pass123` | ✅ ACCEPT | Meets all requirements |
| `MyBank2025` | ✅ ACCEPT | Meets all requirements |
| `Secure99Pass` | ✅ ACCEPT | Meets all requirements |

### 5. Test Email Validation

| Email | Expected | Reason |
|-------|----------|--------|
| `invalid` | ❌ REJECT | No @ symbol |
| `user@` | ❌ REJECT | No domain |
| `user@example.com` | ✅ ACCEPT | Valid format |
| `test.user@domain.co.uk` | ✅ ACCEPT | Valid format |

### 6. Test Name Validation

| Name | Expected | Reason |
|------|----------|--------|
| `J` | ❌ REJECT | Too short (min 2) |
| `John Doe` | ✅ ACCEPT | Valid (letters + space) |
| `Mary-Jane` | ✅ ACCEPT | Valid (letters + hyphen) |
| `John123` | ❌ REJECT | Contains numbers |
| `A` * 101 | ❌ REJECT | Too long (max 100) |

### 7. Test Phone Validation (Optional)

| Phone | Expected | Reason |
|-------|----------|--------|
| `123456789` | ❌ REJECT | Only 9 digits |
| `1234567890` | ✅ ACCEPT | 10 digits |
| `123-456-7890` | ✅ ACCEPT | 10 digits (formatted) |
| `(123) 456-7890` | ✅ ACCEPT | 10 digits (formatted) |

### 8. Test Duplicate Email Prevention

**Step 1:** Sign up with `duplicate@example.com`

**Step 2:** Try signing up again with same email

**Expected Result:**
```
❌ Email already registered
```

### 9. Test Dashboard Features

After login, test:

1. **💰 Check Balance**
   - Should display current balance
   - Should show account holder name
   - Should display masked card number (****1234)

2. **💸 Withdraw**
   - Try withdrawing Rs. 5000 (multiple of 100)
   - Balance should decrease
   - Receipt should generate

3. **💵 Deposit**
   - Try depositing Rs. 10000
   - Balance should increase
   - Receipt should generate

4. **🔐 Change PIN**
   - Enter current PIN: `0000` (for new account)
   - Enter new PIN: `1111`
   - Confirm: `1111`
   - Should be successful

5. **📋 Mini Statement**
   - Should show recent transactions
   - Should display transaction type, amount, balance

6. **🚪 Logout**
   - Should redirect to login page
   - Session should be cleared

### 10. Test Session Timeout

**Step 1:** Login to your account

**Step 2:** Wait 15 minutes (or modify timeout in code)

**Step 3:** Try accessing `/dashboard`

**Expected Result:**
```
Redirect to /login
Session expires after 15 minutes of inactivity
```

### 11. Test Account Lockout

**Step 1:** Go to login page

**Step 2:** Enter valid card number but wrong PIN 3 times

**Expected Result:**
```
After 3 failed attempts:
❌ Account temporarily locked. Please try again in 30 minutes.
```

### 12. Error Handling Tests

**Test 1:** Submit empty form
```
Expected: "All fields are required"
```

**Test 2:** Invalid email format
```
Expected: "Invalid email format"
```

**Test 3:** Passwords don't match
```
Expected: "Passwords do not match"
```

**Test 4:** Weak password
```
Expected: "Password must contain uppercase, lowercase, and digits"
```

## Database Verification

### Check Users Table
```sql
SELECT * FROM users;
```

### Check Accounts Table
```sql
SELECT account_id, card_number, account_holder, balance FROM accounts;
```

### Check Transactions
```sql
SELECT * FROM transactions ORDER BY timestamp DESC LIMIT 10;
```

## Browser Console Checks

Open Developer Tools (F12) and check:

1. **Network Tab:**
   - POST requests to `/login` and `/signup` should have 200 status
   - Session cookies should be set

2. **Application Tab:**
   - Check session storage
   - Verify secure flag on cookies

3. **Console Tab:**
   - No JavaScript errors
   - Warnings are acceptable (Flask debug mode)

## Troubleshooting

### Issue: "Database connection error"
```
Solution: Check data/ folder exists
         Delete data/atm_database.db and restart
```

### Issue: Email validation fails
```
Solution: Use format: something@domain.com
         Email must contain @ and .
```

### Issue: Password validation fails
```
Solution: Use format like: MyPassword123
         Must have: uppercase, lowercase, digits
         Min 6 characters, max 50 characters
```

### Issue: Card number generation fails
```
Solution: Check SecurityManager.validate_card_number()
         Should use Luhn algorithm for validation
```

### Issue: Login fails with correct PIN
```
Solution: Verify card number is exactly 16 digits
         Check if account exists in database
         Try demo accounts first
```

## Success Criteria

All tests pass when:

✅ Can register new user
✅ New user gets valid card number
✅ Can login with new account
✅ Demo accounts work
✅ Password validation works
✅ Email validation works
✅ Duplicate emails rejected
✅ All dashboard features work
✅ Session timeout works
✅ Account lockout works
✅ Database stores all data
✅ No SQL injection possible
✅ No XSS vulnerabilities

## Performance Testing

**Expected Load Times:**
- Login: < 500ms
- Signup: < 1000ms
- Dashboard: < 500ms
- Balance check: < 200ms
- Withdrawal: < 300ms

## Security Testing

**Security Checklist:**
- [ ] Passwords encrypted (SHA-256)
- [ ] PINs encrypted
- [ ] No plaintext passwords stored
- [ ] SQL injection prevented
- [ ] XSS protection enabled
- [ ] CSRF tokens (if applicable)
- [ ] Session tokens secure
- [ ] Account lockout working
- [ ] Failed attempts tracked
- [ ] Audit logging enabled
