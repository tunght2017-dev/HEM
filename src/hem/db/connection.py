from __future__ import annotations
import sqlite3
from pathlib import Path
from .schema import SCHEMA_SQL
from ..core.config import db_path

def get_conn(path: Path | None = None) -> sqlite3.Connection:
    p = Path(path) if path else db_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(p))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA busy_timeout = 5000;")
    return conn

def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA_SQL)
    conn.commit()

def init_db_file(path: Path | None = None) -> Path:
    p = Path(path) if path else db_path()
    conn = get_conn(p)
    try:
        init_db(conn)
    finally:
        conn.close()
    return p
