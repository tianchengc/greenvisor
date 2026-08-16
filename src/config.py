import os
import shutil
from pathlib import Path
from typing import Optional, Dict, Any

# Installed Skill Package Directory (where plugin scripts & schema reside)
SKILL_DIR = Path(__file__).resolve().parent.parent

# User Active Workspace Directory (where user stores Pending, Processed, Reports, receipts.db)
USER_WORKSPACE_DIR = Path(os.environ.get("GREENVISOR_WORKSPACE", Path.cwd()))

# Obsidian-Compatible User Vault Directories
PENDING_DIR = USER_WORKSPACE_DIR / "Pending"
PROCESSED_DIR = USER_WORKSPACE_DIR / "Processed"
DUPLICATES_DIR = USER_WORKSPACE_DIR / "Duplicates_Archive"
REPORTS_DIR = USER_WORKSPACE_DIR / "Reports"

# Single Source of Truth Database Path & Living Memory File Path (User Workspace)
DB_PATH = USER_WORKSPACE_DIR / "receipts.db"
PROFILE_FILE = USER_WORKSPACE_DIR / "profile.md"

# Schema & Template Locations (Skill Package Templates)
SCHEMA_FILE = SKILL_DIR / "schema.sql"
PROFILE_TEMPLATE_FILE = SKILL_DIR / "profile_template.md"

def ensure_workspace_environment(target_dir: Optional[Path] = None) -> Dict[str, Any]:
    """
    Scaffolds the GreenVisor running environment in target_dir (defaults to USER_WORKSPACE_DIR).
    Ensures required directories (Pending, Processed, Duplicates_Archive, Reports) and default
    files (profile.md) exist.
    """
    base = Path(target_dir) if target_dir else USER_WORKSPACE_DIR
    base.mkdir(parents=True, exist_ok=True)

    dirs = [
        base / "Pending",
        base / "Processed",
        base / "Duplicates_Archive",
        base / "Reports"
    ]

    created = []
    for folder in dirs:
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created.append(str(folder))

    prof_file = base / "profile.md"
    if not prof_file.exists() and PROFILE_TEMPLATE_FILE.exists():
        shutil.copy(PROFILE_TEMPLATE_FILE, prof_file)
        created.append(str(prof_file))

    return {
        "workspace_dir": str(base),
        "created_items": created,
        "profile_file": str(prof_file)
    }



