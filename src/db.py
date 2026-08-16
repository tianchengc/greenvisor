import os
import sqlite3
from pathlib import Path
from typing import List, Dict, Any, Optional

# Installed Skill Package & User Workspace Path Resolutions
SKILL_DIR = Path(__file__).resolve().parent.parent
USER_WORKSPACE_DIR = Path(os.environ.get("GREENVISOR_WORKSPACE", Path.cwd()))
DB_PATH = USER_WORKSPACE_DIR / "receipts.db"
SCHEMA_FILE = SKILL_DIR / "schema.sql"

def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Connects to SQLite database with foreign keys enabled."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db(db_path: Path = DB_PATH, schema_path: Path = SCHEMA_FILE) -> None:
    """Initializes the database schema if tables do not exist."""
    conn = get_connection(db_path)
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    conn.executescript(schema_sql)
    conn.commit()
    conn.close()

def log_home_office_expense(
    business_entity_id: str,
    tax_year: int,
    jurisdiction: str,
    property_address: str,
    total_home_sqft: float,
    office_sqft: float,
    business_use_percentage: float,
    expense_type: str,
    total_expense_amount: float,
    deductible_amount: float,
    notes: Optional[str] = "",
    db_path: Path = DB_PATH
) -> int:
    """Inserts a home office expense record into receipts.db."""
    init_db(db_path)
    conn = get_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO home_office_expenses (
            business_entity_id, tax_year, jurisdiction, property_address,
            total_home_sqft, office_sqft, business_use_percentage,
            expense_type, total_expense_amount, deductible_amount, notes
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        business_entity_id, tax_year, jurisdiction, property_address,
        total_home_sqft, office_sqft, business_use_percentage,
        expense_type, total_expense_amount, deductible_amount, notes
    ))
    record_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return record_id

def get_home_office_expenses(business_entity_id: str, tax_year: int, db_path: Path = DB_PATH) -> List[Dict[str, Any]]:
    """Retrieves all home office expenses for an entity and tax year."""
    init_db(db_path)
    conn = get_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM home_office_expenses
        WHERE business_entity_id = ? AND tax_year = ?
        ORDER BY expense_type ASC
    """, (business_entity_id, tax_year))
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]
