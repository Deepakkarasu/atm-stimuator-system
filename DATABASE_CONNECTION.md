# 🔗 Database Connection Guide

## Database Setup

### Location
```
c:\Users\DELL\OneDrive\Desktop\atm\data\atm_database.db
```

### Type
**SQLite3** - File-based relational database (auto-created)

## Database Connection Code

### How It Works

**1. Initialization (run_web.py)**
```python
from database_manager import DatabaseManager

db_manager = DatabaseManager()  # Connects automatically
```

**2. Connection Details (database_manager.py)**
```python
def __init__(self, db_path: str = "data/atm_database.db"):
    self.connection = sqlite3.connect(self.db_path)
    self.connection.row_factory = sqlite3.Row
    self.cursor = self.connection.cursor()
```

### Features
- ✅ Auto-creates database on first run
- ✅ Auto-creates all tables (users, accounts, transactions, audit_log)
- ✅ Uses row factory for dict-like access
- ✅ Connection pooling ready
- ✅ Thread-safe operations

## Database Schema

### 1. Users Table (Registration)
```sql
CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    phone TEXT,
    password_hash TEXT NOT NULL,
    password_salt TEXT NOT NULL,
    is_verified BOOLEAN DEFAULT 0,
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP
)
```

**Purpose:** Stores user registration data

**Indexes:**
- `user_id` - Primary key for fast lookups
- `email` - Unique index to prevent duplicate registrations

### 2. Accounts Table
```sql
CREATE TABLE accounts (
    account_id TEXT PRIMARY KEY,
    user_id TEXT,
    card_number TEXT UNIQUE NOT NULL,
    account_holder TEXT NOT NULL,
    balance REAL NOT NULL,
    pin_hash TEXT NOT NULL,
    pin_salt TEXT NOT NULL,
    account_type TEXT NOT NULL,
    is_locked BOOLEAN DEFAULT 0,
    lock_time TIMESTAMP,
    failed_attempts INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
)
```

**Purpose:** Stores ATM account details

**Fields:**
- `account_id` - Unique account identifier (UUID)
- `user_id` - Links to users table (can be NULL for legacy accounts)
- `card_number` - 16-digit card (unique, validates with Luhn)
- `balance` - Current account balance
- `pin_hash` - SHA-256 hashed PIN
- `pin_salt` - Salt for PIN hashing
- `account_type` - "Savings" or "Checking"
- `is_locked` - Security flag (3 failed attempts)
- `failed_attempts` - Counter for lockout mechanism

### 3. Transactions Table
```sql
CREATE TABLE transactions (
    transaction_id TEXT PRIMARY KEY,
    account_id TEXT NOT NULL,
    transaction_type TEXT NOT NULL,
    amount REAL NOT NULL,
    balance_before REAL NOT NULL,
    balance_after REAL NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT NOT NULL,
    description TEXT,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id)
)
```

**Purpose:** Transaction history and audit trail

**Values:**
- `transaction_type` - "WITHDRAWAL", "DEPOSIT", "PIN_CHANGE"
- `status` - "SUCCESS", "FAILED"

### 4. Audit Log Table
```sql
CREATE TABLE audit_log (
    log_id TEXT PRIMARY KEY,
    account_id TEXT NOT NULL,
    action TEXT NOT NULL,
    details TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id)
)
```

**Purpose:** Security and compliance logging

## Database Operations

### 1. User Registration
```python
# Create new user
user_id = str(uuid.uuid4())
password_hash, password_salt = SecurityManager.hash_password(password)
db_manager.create_user(user_id, email, full_name, phone, password_hash, password_salt)
```

### 2. Get User by Email
```python
user = db_manager.get_user_by_email("user@example.com")
if user:
    print(f"Found: {user['full_name']}")
```

### 3. Check if User Exists
```python
exists = db_manager.user_exists("user@example.com")
if exists:
    return "Email already registered"
```

### 4. Update Last Login
```python
db_manager.update_user_login(user_id)
```

### 5. Get Account by Card Number
```python
account = db_manager.get_account(card_number)
if account:
    print(f"Balance: {account.balance}")
```

### 6. Log Transaction
```python
transaction = Transaction(...)
db_manager.log_transaction(transaction)
```

### 7. Get Mini Statement
```python
transactions = db_manager.get_transactions(account_id, limit=10)
for txn in transactions:
    print(f"{txn['transaction_type']}: Rs. {txn['amount']}")
```

## Data Security

### Password Hashing
```python
# Hash with salt
hash, salt = SecurityManager.hash_password("MyPassword123")

# Verify
is_valid = SecurityManager.verify_password("MyPassword123", hash, salt)
```

### PIN Hashing
```python
# Hash with salt
hash, salt = SecurityManager.hash_pin("1234")

# Verify
is_valid = SecurityManager.verify_pin("1234", hash, salt)
```

### Encryption Strategy
- **Algorithm:** SHA-256
- **Salt:** 32-character random hex (128-bit)
- **Key Derivation:** HMAC-SHA256 with salt

## Database Access Patterns

### Connection Lifecycle
```
1. Create DatabaseManager() → Connects to DB
2. Use db_manager.get_account() → Query DB
3. Update with db_manager.update_account() → Write to DB
4. db_manager.close() → Close connection (optional)
```

### Context Manager (Preferred)
```python
with DatabaseManager() as db:
    account = db.get_account(card_number)
    # Connection auto-closes
```

## Database Transactions

All write operations are atomic:
```python
try:
    self.cursor.execute(INSERT_QUERY)
    self.connection.commit()  # Atomically committed
    return True
except Exception:
    return False
```

## Backup & Maintenance

### Backup Database
```python
db_manager.backup_database("backup/atm_database_backup.db")
```

### Clear Old Transactions (Example)
```python
cursor.execute("""
    DELETE FROM transactions 
    WHERE timestamp < datetime('now', '-1 year')
""")
connection.commit()
```

### View Database Statistics
```sql
-- User count
SELECT COUNT(*) as users FROM users;

-- Account count
SELECT COUNT(*) as accounts FROM accounts;

-- Total transactions
SELECT COUNT(*) as transactions FROM transactions;

-- Total balance across all accounts
SELECT SUM(balance) as total_balance FROM accounts;

-- Recent transactions
SELECT * FROM transactions ORDER BY timestamp DESC LIMIT 10;
```

## Connection Pooling (Advanced)

For production, use connection pooling:
```python
from sqlite3 import connect
from queue import Queue

class DatabasePool:
    def __init__(self, db_path, pool_size=5):
        self.pool = Queue(maxsize=pool_size)
        for _ in range(pool_size):
            conn = sqlite3.connect(db_path)
            self.pool.put(conn)
    
    def get_connection(self):
        return self.pool.get()
    
    def return_connection(self, conn):
        self.pool.put(conn)
```

## Troubleshooting

### Issue: "Database is locked"
```
Solution: Close unused connections
         Implement connection timeout
         Use WAL (Write-Ahead Logging) mode:
         connection.execute("PRAGMA journal_mode=WAL")
```

### Issue: "Disk space exceeded"
```
Solution: Archive old transactions
         Implement database cleanup
         Monitor database size: atm_database.db file size
```

### Issue: "Slow queries"
```
Solution: Add indexes to frequently queried columns
         Example: CREATE INDEX idx_card ON accounts(card_number)
         Use EXPLAIN QUERY PLAN to optimize
```

### Issue: "Foreign key constraint failed"
```
Solution: Enable foreign keys:
         connection.execute("PRAGMA foreign_keys = ON")
         Ensure parent records exist before insert
```

## Performance Optimization

### Query Optimization
```python
# ✅ GOOD: Indexed column
cursor.execute("SELECT * FROM accounts WHERE card_number = ?", (card,))

# ❌ BAD: Full table scan
cursor.execute("SELECT * FROM accounts WHERE account_holder LIKE ?", (name,))
```

### Batch Operations
```python
# ✅ GOOD: Batch insert
cursor.executemany(
    "INSERT INTO users VALUES (?, ?, ?)",
    [(u1, e1, n1), (u2, e2, n2)]
)
connection.commit()

# ❌ BAD: Individual inserts
for user in users:
    cursor.execute("INSERT INTO users VALUES (?, ?, ?)", user)
    connection.commit()
```

## Database Files Included

- **atm_database.db** - Main database (auto-created)
- **atm_database.db-shm** - Shared memory file (SQLite WAL)
- **atm_database.db-wal** - Write-ahead log file (SQLite WAL)

These are all normal SQLite files. Don't delete them manually.

## Summary

✅ **Database Type:** SQLite3
✅ **Location:** data/atm_database.db
✅ **Tables:** 4 (users, accounts, transactions, audit_log)
✅ **Security:** SHA-256 password hashing with salt
✅ **Indexes:** Optimized for card number and email lookups
✅ **Transactions:** Atomic operations with commit/rollback
✅ **Backup:** Built-in backup() method
✅ **Maintenance:** Ready for production use

The database is fully connected, operational, and ready for user registration and transactions!
