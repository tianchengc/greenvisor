-- Database Schema for GreenVisor Accountant (receipts.db)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_name TEXT NOT NULL,
    original_file_path TEXT NOT NULL,
    processed_file_path TEXT NOT NULL,
    vendor_name TEXT NOT NULL,
    transaction_date TEXT NOT NULL, -- YYYY-MM-DD
    transaction_time TEXT,          -- HH:MM
    total_amount REAL NOT NULL,
    tax_amount REAL DEFAULT 0.0,
    card_last_4 TEXT,
    business_entity_id TEXT NOT NULL,
    tax_category TEXT NOT NULL,
    raw_ocr_text TEXT,
    review_needed BOOLEAN DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS receipt_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    receipt_id INTEGER NOT NULL,
    raw_item_name TEXT NOT NULL,
    expanded_item_name TEXT NOT NULL,
    quantity REAL DEFAULT 1.0,
    unit_price REAL,
    total_price REAL,
    FOREIGN KEY (receipt_id) REFERENCES receipts(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS bank_reconciliations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    receipt_id INTEGER NULLABLE,
    bank_transaction_date TEXT NOT NULL,
    bank_description TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT CHECK(status IN ('MATCHED', 'MISSING_RECEIPT', 'UNCLAIMED_RECEIPT')),
    FOREIGN KEY (receipt_id) REFERENCES receipts(id)
);
