import os, sqlite3
from contextlib import contextmanager
DB_PATH = os.getenv('DATABASE_PATH', 'bhashabuddy.db')

@contextmanager
def connection():
    os.makedirs(os.path.dirname(DB_PATH) or '.', exist_ok=True)
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    try:
        yield db
        db.commit()
    finally:
        db.close()

def init_db():
    with connection() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL COLLATE NOCASE UNIQUE, created_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
        db.execute('''CREATE TABLE IF NOT EXISTS transactions(id INTEGER PRIMARY KEY AUTOINCREMENT, customer_id INTEGER, amount REAL NOT NULL, type TEXT NOT NULL CHECK(type IN ('CREDIT','PAYMENT','EXPENSE')), description TEXT DEFAULT '', created_at TEXT DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(customer_id) REFERENCES customers(id))''')
        db.execute('''CREATE TABLE IF NOT EXISTS shop_profile(id INTEGER PRIMARY KEY CHECK(id=1), shop_name TEXT NOT NULL DEFAULT 'Sharma General Store', owner_name TEXT DEFAULT '', phone TEXT DEFAULT '', address TEXT DEFAULT '', business_type TEXT DEFAULT 'Kirana / Grocery', notes TEXT DEFAULT '')''')
        db.execute('''CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL COLLATE NOCASE UNIQUE, quantity REAL NOT NULL DEFAULT 0, unit TEXT NOT NULL DEFAULT 'kg', purchase_price REAL DEFAULT 0, selling_price REAL DEFAULT 0, min_stock REAL DEFAULT 0, updated_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
        db.execute('''CREATE TABLE IF NOT EXISTS restock_items(id INTEGER PRIMARY KEY AUTOINCREMENT, product_name TEXT NOT NULL, quantity REAL DEFAULT 1, unit TEXT DEFAULT '', status TEXT NOT NULL DEFAULT 'PENDING', created_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
        # Safe schema migration for databases created by earlier BhashaBuddy versions.
        shop_cols = {r['name'] for r in db.execute('PRAGMA table_info(shop_profile)').fetchall()}
        if 'notes' not in shop_cols:
            db.execute("ALTER TABLE shop_profile ADD COLUMN notes TEXT DEFAULT ''")
        db.execute("INSERT OR IGNORE INTO shop_profile(id) VALUES (1)")
        if db.execute('SELECT COUNT(*) n FROM customers').fetchone()['n'] == 0:
            db.executemany('INSERT INTO customers(name) VALUES (?)', [('Ramesh',),('Sita',),('Ravi',)])
            rid = db.execute("SELECT id FROM customers WHERE name='Ramesh'").fetchone()['id']
            sid = db.execute("SELECT id FROM customers WHERE name='Sita'").fetchone()['id']
            db.execute('INSERT INTO transactions(customer_id,amount,type,description) VALUES (?,?,?,?)',(rid,1200,'CREDIT','Demo opening balance'))
            db.execute('INSERT INTO transactions(customer_id,amount,type,description) VALUES (?,?,?,?)',(sid,450,'CREDIT','Demo opening balance'))

def dashboard_data():
    with connection() as db:
        t=db.execute('''SELECT COALESCE(SUM(CASE WHEN type='CREDIT' THEN amount ELSE 0 END),0) credit, COALESCE(SUM(CASE WHEN type='PAYMENT' THEN amount ELSE 0 END),0) payments, COALESCE(SUM(CASE WHEN type='EXPENSE' THEN amount ELSE 0 END),0) expenses FROM transactions WHERE date(created_at)=date('now','localtime')''').fetchone()
        o=db.execute("SELECT COALESCE(SUM(CASE WHEN type='CREDIT' THEN amount WHEN type='PAYMENT' THEN -amount ELSE 0 END),0) total FROM transactions").fetchone()['total']
        low=db.execute('SELECT COUNT(*) n FROM products WHERE quantity<=min_stock').fetchone()['n']
        pending=db.execute("SELECT COUNT(*) n FROM restock_items WHERE status='PENDING'").fetchone()['n']
        m=db.execute("SELECT COALESCE(SUM(CASE WHEN type='PAYMENT' THEN amount ELSE 0 END),0) received, COALESCE(SUM(CASE WHEN type='EXPENSE' THEN amount ELSE 0 END),0) expenses FROM transactions WHERE strftime('%Y-%m',created_at)=strftime('%Y-%m','now','localtime')").fetchone()
        return {'today_credit':t['credit'],'today_payments':t['payments'],'today_expenses':t['expenses'],'outstanding':o,'low_stock':low,'pending_restock':pending,'month_received':m['received'],'month_expenses':m['expenses'],'month_net':m['received']-m['expenses']}
