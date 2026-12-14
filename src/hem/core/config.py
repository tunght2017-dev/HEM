from __future__ import annotations
import os
from pathlib import Path

APP_NAME = "HEM - Human & Equipment Management"
APP_VERSION = "0.1.0-dev"
DEFAULT_DB_NAME = "hem.db"

def workspace_root() -> Path:
    # Fixed to HEM workspace
    return Path(__file__).resolve().parents[3]

def data_dir() -> Path:
    p = workspace_root() / "data"
    p.mkdir(parents=True, exist_ok=True)
    return p

def db_path() -> Path:
    override = os.environ.get("HEM_DB_PATH")
    if override:
        return Path(override)
    return data_dir() / DEFAULT_DB_NAME

def backup_dir() -> Path:
    p = workspace_root() / "backups"
    p.mkdir(parents=True, exist_ok=True)
    return p

def now_iso() -> str:
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
