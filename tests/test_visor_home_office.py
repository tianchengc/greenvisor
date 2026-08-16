#!/usr/bin/env python3
"""
Test Suite for GreenVisor Home Office Tax Estimator Skill
Tests environment scaffolding, profile template initialization, and SQLite database schema setup.
"""
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from src.config import ensure_workspace_environment, PROFILE_TEMPLATE_FILE, SKILL_DIR
from src.db import init_db, get_connection

class TestVisorHomeOffice(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_workspace = Path(self.temp_dir.name)
        self.test_db_path = self.test_workspace / "test_receipts.db"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_ensure_workspace_environment(self):
        result = ensure_workspace_environment(self.test_workspace)

        self.assertTrue((self.test_workspace / "Pending").exists())
        self.assertTrue((self.test_workspace / "Processed").exists())
        self.assertTrue((self.test_workspace / "Duplicates_Archive").exists())
        self.assertTrue((self.test_workspace / "Reports").exists())
        self.assertTrue((self.test_workspace / "profile.md").exists())

        with open(self.test_workspace / "profile.md", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("GreenVisor Living Memory", content)
        self.assertIn("Home Office Profiles", content)

    def test_database_initialization(self):
        init_db(self.test_db_path)
        self.assertTrue(self.test_db_path.exists())

        conn = get_connection(self.test_db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row["name"] for row in cursor.fetchall()]
        conn.close()

        self.assertIn("receipts", tables)
        self.assertIn("receipt_items", tables)

if __name__ == "__main__":
    unittest.main()
