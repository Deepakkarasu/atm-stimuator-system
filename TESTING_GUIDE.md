# ATM SIMULATOR SYSTEM - TESTING GUIDE

## Test Execution Summary

### Quick Start Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_security.py -v

# Run specific test class
pytest tests/test_account.py::TestWithdrawal -v

# Run specific test function
pytest tests/test_account.py::TestWithdrawal::test_valid_withdrawal -v
```

---

## Test Coverage

### 1. Security Module Tests (`test_security.py`)

#### PIN Hashing Tests
- ✓ `test_hash_pin_creates_hash` - Verify hash is created
- ✓ `test_hash_pin_with_salt` - Verify salt handling
- ✓ `test_verify_pin_correct` - Verify correct PIN
- ✓ `test_verify_pin_incorrect` - Verify incorrect PIN rejection
- ✓ `test_hash_pin_different_salts` - Verify salt uniqueness

#### Card Validation Tests
- ✓ `test_valid_card_number` - Verify valid card
- ✓ `test_invalid_card_length` - Verify length validation
- ✓ `test_invalid_card_non_numeric` - Verify numeric validation
- ✓ `test_invalid_card_luhn` - Verify Luhn algorithm
- ✓ `test_multiple_valid_cards` - Verify multiple cards

#### PIN Format Tests
- ✓ `test_valid_pin_format` - Verify valid PIN
- ✓ `test_invalid_pin_length_short` - Verify length validation
- ✓ `test_invalid_pin_length_long` - Verify length validation
- ✓ `test_invalid_pin_non_numeric` - Verify numeric validation
- ✓ `test_invalid_pin_empty` - Verify empty PIN rejection

#### Amount Validation Tests
- ✓ `test_valid_withdrawal_amount` - Verify valid amount
- ✓ `test_invalid_amount_below_minimum` - Verify minimum check
- ✓ `test_invalid_amount_above_maximum` - Verify maximum check
- ✓ `test_invalid_amount_not_multiple` - Verify multiple check
- ✓ `test_valid_deposit_amount` - Verify deposit amount
- ✓ `test_invalid_amount_non_numeric` - Verify numeric check

#### Account Lockout Tests
- ✓ `test_is_account_locked_none` - Verify None handling
- ✓ `test_is_account_locked_recent` - Verify recent lockout
- ✓ `test_is_account_locked_expired` - Verify lockout expiry

#### Input Sanitization Tests
- ✓ `test_sanitize_removes_quotes` - Verify quote removal
- ✓ `test_sanitize_removes_sql_keywords` - Verify SQL removal
- ✓ `test_sanitize_limits_length` - Verify length limiting

#### Validation Manager Tests
- ✓ `test_validate_account_holder_name_valid` - Verify valid name
- ✓ `test_validate_account_holder_name_invalid_short` - Verify short name
- ✓ `test_validate_account_holder_name_invalid_long` - Verify long name
- ✓ `test_validate_account_holder_name_invalid_characters` - Verify characters
- ✓ `test_validate_email_valid` - Verify valid email
- ✓ `test_validate_email_invalid_no_at` - Verify @ requirement
- ✓ `test_validate_email_invalid_no_dot` - Verify dot requirement
- ✓ `test_validate_phone_valid` - Verify valid phone
- ✓ `test_validate_phone_valid_formatted` - Verify formatted phone
- ✓ `test_validate_phone_invalid_length` - Verify phone length

**Total Security Tests**: 30

---

### 2. Account Module Tests (`test_account.py`)

#### Account Basics Tests
- ✓ `test_account_creation` - Verify account creation
- ✓ `test_verify_pin_correct` - Verify correct PIN
- ✓ `test_verify_pin_incorrect` - Verify incorrect PIN
- ✓ `test_get_balance` - Verify balance retrieval
- ✓ `test_get_account_info` - Verify account info

#### Withdrawal Tests
- ✓ `test_valid_withdrawal` - Verify valid withdrawal
- ✓ `test_withdrawal_insufficient_balance` - Verify balance check
- ✓ `test_withdrawal_invalid_amount_not_multiple` - Verify multiple check
- ✓ `test_withdrawal_invalid_amount_too_small` - Verify minimum check
- ✓ `test_withdrawal_invalid_amount_too_large` - Verify maximum check
- ✓ `test_multiple_withdrawals` - Verify multiple withdrawals

#### Deposit Tests
- ✓ `test_valid_deposit` - Verify valid deposit
- ✓ `test_deposit_invalid_amount_not_multiple` - Verify multiple check
- ✓ `test_deposit_invalid_amount_too_small` - Verify minimum check
- ✓ `test_deposit_invalid_amount_too_large` - Verify maximum check
- ✓ `test_multiple_deposits` - Verify multiple deposits

#### PIN Change Tests
- ✓ `test_change_pin_valid` - Verify valid PIN change
- ✓ `test_change_pin_wrong_old_pin` - Verify old PIN check
- ✓ `test_change_pin_same_as_old` - Verify PIN difference
- ✓ `test_change_pin_invalid_format` - Verify format check

#### Account Lockout Tests
- ✓ `test_lock_account` - Verify account locking
- ✓ `test_unlock_account` - Verify account unlocking
- ✓ `test_increment_failed_attempts` - Verify attempt increment
- ✓ `test_reset_failed_attempts` - Verify attempt reset

#### Savings Account Tests
- ✓ `test_savings_account_creation` - Verify creation
- ✓ `test_calculate_interest` - Verify interest calculation

#### Checking Account Tests
- ✓ `test_checking_account_creation` - Verify creation
- ✓ `test_withdrawal_with_overdraft` - Verify overdraft

**Total Account Tests**: 25

---

### 3. Integration Tests

#### Manual Integration Tests

**Test Case 1: Complete Login Flow**
```
1. Start application
2. Select "2. Initialize Sample Data"
3. Verify accounts created
4. Select "1. Login"
5. Enter: Card 4532015112830366, PIN 1234
6. Verify: Welcome message displayed
7. Verify: Operations menu shown
```

**Test Case 2: Withdrawal Flow**
```
1. Login with valid credentials
2. Select "2. Withdraw Cash"
3. Enter: 5000
4. Verify: Success message
5. Verify: Receipt displayed
6. Verify: Balance updated
7. Select "1. Check Balance"
8. Verify: New balance = 45000
```

**Test Case 3: Deposit Flow**
```
1. Login with valid credentials
2. Select "3. Deposit Cash"
3. Enter: 10000
4. Verify: Success message
5. Verify: Receipt displayed
6. Verify: Balance updated
7. Select "1. Check Balance"
8. Verify: New balance increased
```

**Test Case 4: PIN Change Flow**
```
1. Login with valid credentials
2. Select "4. Change PIN"
3. Enter: Old PIN 1234, New PIN 5678
4. Verify: Success message
5. Select "6. Logout"
6. Login with new PIN 5678
7. Verify: Login successful
```

**Test Case 5: Failed Authentication**
```
1. Select "1. Login"
2. Enter: Card 4532015112830366, PIN 9999
3. Verify: Error message
4. Retry 2 more times with wrong PIN
5. Verify: Account locked message
6. Wait 30 minutes or restart
7. Verify: Can login again
```

**Test Case 6: Mini Statement**
```
1. Login with valid credentials
2. Perform withdrawal (5000)
3. Perform deposit (10000)
4. Select "5. Mini Statement"
5. Verify: Last 10 transactions shown
6. Verify: Withdrawal and deposit visible
7. Verify: Balances correct
```

**Test Case 7: Invalid Amount**
```
1. Login with valid credentials
2. Select "2. Withdraw Cash"
3. Enter: 1050 (not multiple of 100)
4. Verify: Error message
5. Enter: 60000 (exceeds max)
6. Verify: Error message
7. Enter: 50 (below minimum)
8. Verify: Error message
```

**Test Case 8: Insufficient Balance**
```
1. Login with balance 50000
2. Select "2. Withdraw Cash"
3. Enter: 60000
4. Verify: Insufficient balance error
5. Verify: Balance unchanged
```

---

## Test Results Summary

### Expected Results

| Test Category | Total Tests | Expected Pass | Coverage |
|---------------|-------------|--------------|----------|
| Security | 30 | 30 | 100% |
| Account | 25 | 25 | 100% |
| Integration | 8 | 8 | 100% |
| **Total** | **63** | **63** | **100%** |

### Code Coverage Target

- **Overall Coverage**: 90%+
- **Critical Paths**: 100%
- **Authentication**: 100%
- **Transactions**: 100%
- **Database**: 90%+
- **Error Handling**: 100%

---

## Performance Tests

### Expected Performance Metrics

| Operation | Expected Time | Actual Time | Status |
|-----------|---------------|-------------|--------|
| Authentication | < 100ms | - | ⏳ |
| Balance Inquiry | < 50ms | - | ⏳ |
| Withdrawal | < 200ms | - | ⏳ |
| Deposit | < 200ms | - | ⏳ |
| PIN Change | < 150ms | - | ⏳ |
| Mini Statement | < 100ms | - | ⏳ |
| Database Query | < 30ms | - | ⏳ |

---

## Security Tests

### Security Validation Checklist

- ✓ PIN hashing with SHA-256
- ✓ Card validation with Luhn algorithm
- ✓ Account lockout after 3 failed attempts
- ✓ Session timeout after 15 minutes
- ✓ Input sanitization (SQL injection prevention)
- ✓ Transaction logging with audit trail
- ✓ Failed attempt logging
- ✓ PIN change verification
- ✓ Card number masking in display
- ✓ Database file permissions

---

## Test Execution Steps

### Step 1: Setup Environment
```bash
# Create virtual environment (optional)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Run Unit Tests
```bash
# Run all tests
pytest tests/ -v

# Run with detailed output
pytest tests/ -vv

# Run with print statements
pytest tests/ -s

# Run specific test file
pytest tests/test_security.py -v
```

### Step 3: Generate Coverage Report
```bash
# Generate coverage report
pytest tests/ --cov=src --cov-report=html

# View report
# Open htmlcov/index.html in browser
```

### Step 4: Run Integration Tests
```bash
# Start application
python src/main.py

# Follow manual test cases above
```

### Step 5: Performance Testing
```bash
# Run with timing
pytest tests/ -v --durations=10

# Profile specific test
pytest tests/test_account.py::TestWithdrawal::test_valid_withdrawal -v
```

---

## Test Data

### Sample Test Accounts

```python
accounts = [
    {
        "card": "4532015112830366",
        "pin": "1234",
        "name": "John Doe",
        "balance": 50000,
        "type": "Savings"
    },
    {
        "card": "5425233010103442",
        "pin": "5678",
        "name": "Jane Smith",
        "balance": 75000,
        "type": "Checking"
    },
    {
        "card": "6011111111111117",
        "pin": "9012",
        "name": "Robert Johnson",
        "balance": 100000,
        "type": "Savings"
    }
]
```

---

## Troubleshooting Tests

### Issue: Tests fail with "ModuleNotFoundError"

**Solution**:
```bash
# Ensure src directory is in Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"
pytest tests/ -v
```

### Issue: Database locked error

**Solution**:
```bash
# Delete test database
rm data/atm_database.db

# Run tests again
pytest tests/ -v
```

### Issue: Import errors

**Solution**:
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Clear Python cache
find . -type d -name __pycache__ -exec rm -r {} +
```

---

## Continuous Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run tests
      run: |
        pytest tests/ -v --cov=src
```

---

## Test Maintenance

### Regular Tasks

- **Weekly**: Run full test suite
- **Monthly**: Review and update tests
- **Quarterly**: Performance testing
- **Annually**: Security audit

### Adding New Tests

1. Create test function in appropriate file
2. Use descriptive names: `test_<feature>_<scenario>`
3. Include docstring explaining test
4. Use fixtures for setup
5. Run tests to verify
6. Update coverage report

---

## Sign-Off

**Test Execution Date**: [To be filled]
**Tester Name**: [To be filled]
**Status**: [PASS/FAIL]
**Coverage**: [XX%]
**Notes**: [Any observations]

---

**Document Version**: 1.0
**Last Updated**: January 2024
**Status**: Ready for Testing
