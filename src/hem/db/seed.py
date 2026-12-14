from __future__ import annotations
from ..core.security import hash_password
from ..core.config import now_iso

DEFAULT_ROLES = [
    ("ADMIN", "Quản trị viên"),
    ("MANAGER", "Quản lý"),
    ("STAFF", "Nhân viên"),
    ("VIEWER", "Chỉ xem"),
]

def seed_defaults(conn):
    cur = conn.cursor()
    for code, name in DEFAULT_ROLES:
        cur.execute("INSERT OR IGNORE INTO roles(code,name) VALUES(?,?)", (code, name))
    # default admin only if no users
    cur.execute("SELECT COUNT(*) AS c FROM users")
    if cur.fetchone()["c"] == 0:
        cur.execute("SELECT id FROM roles WHERE code='ADMIN'")
        role_id = cur.fetchone()["id"]
        cur.execute(
            "INSERT INTO users(username,password_hash,full_name,role_id,is_active,must_change_password,created_at) VALUES(?,?,?,?,1,1,?)",
            ("admin", hash_password("Admin@123"), "Quản trị viên", role_id, now_iso()),
        )
    # default warehouse/category
    cur.execute("INSERT OR IGNORE INTO warehouses(code,name,location) VALUES('KHO-CHINH','Kho chính','Mặc định')")
    cur.execute("INSERT OR IGNORE INTO equipment_categories(code,name) VALUES('TB-CHUNG','Thiết bị chung')")
    conn.commit()
