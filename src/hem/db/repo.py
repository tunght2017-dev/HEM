from __future__ import annotations
from typing import Any, Optional
from ..core.config import now_iso

class Repo:
    def __init__(self, conn):
        self.conn = conn

    # --- generic helpers ---
    def rows(self, sql: str, params: tuple = ()):
        cur = self.conn.execute(sql, params)
        return [dict(r) for r in cur.fetchall()]

    def one(self, sql: str, params: tuple = ()):
        cur = self.conn.execute(sql, params)
        r = cur.fetchone()
        return dict(r) if r else None

    def audit(self, user_id, action, entity, entity_id=None, detail=None):
        self.conn.execute(
            "INSERT INTO audit_logs(user_id,action,entity,entity_id,detail,created_at) VALUES(?,?,?,?,?,?)",
            (user_id, action, entity, str(entity_id) if entity_id is not None else None, detail, now_iso()),
        )

    # --- auth/users ---
    def get_user_by_username(self, username: str):
        return self.one(
            "SELECT u.*, r.code as role_code, r.name as role_name FROM users u JOIN roles r ON r.id=u.role_id WHERE u.username=?",
            (username,),
        )

    def get_user(self, user_id: int):
        return self.one("SELECT u.*, r.code as role_code, r.name as role_name FROM users u JOIN roles r ON r.id=u.role_id WHERE u.id=?", (user_id,))

    def update_password(self, user_id: int, password_hash: str, must_change: bool=False, actor_id=None):
        self.conn.execute("UPDATE users SET password_hash=?, must_change_password=? WHERE id=?", (password_hash, 1 if must_change else 0, user_id))
        self.audit(actor_id, 'UPDATE_PASSWORD', 'users', user_id, None)

    def list_roles(self):
        return self.rows("SELECT * FROM roles ORDER BY id")

    def list_users(self):
        return self.rows("SELECT u.id,u.username,u.full_name,u.is_active,u.created_at,r.code as role_code,r.name as role_name FROM users u JOIN roles r ON r.id=u.role_id ORDER BY u.id DESC")

    def create_user(self, username, password_hash, full_name, role_code, actor_id=None):
        role = self.one("SELECT id FROM roles WHERE code=?", (role_code,))
        if not role:
            raise ValueError("Vai trò không hợp lệ")
        cur = self.conn.execute(
            "INSERT INTO users(username,password_hash,full_name,role_id,is_active,created_at) VALUES(?,?,?,?,1,?)",
            (username.strip(), password_hash, full_name.strip(), role['id'], now_iso()),
        )
        self.audit(actor_id, "CREATE", "users", cur.lastrowid, f"username={username}")
        return cur.lastrowid

    def set_user_active(self, user_id: int, active: bool, actor_id=None):
        self.conn.execute("UPDATE users SET is_active=? WHERE id=?", (1 if active else 0, user_id))
        self.audit(actor_id, "UPDATE", "users", user_id, f"is_active={active}")

    # --- departments ---
    def list_departments(self):
        return self.rows("SELECT d.*, p.name as parent_name FROM departments d LEFT JOIN departments p ON p.id=d.parent_id ORDER BY d.id DESC")

    def create_department(self, code, name, parent_id=None, actor_id=None):
        cur = self.conn.execute(
            "INSERT INTO departments(code,name,parent_id,is_active,created_at) VALUES(?,?,?,1,?)",
            (code.strip(), name.strip(), parent_id, now_iso()),
        )
        self.audit(actor_id, "CREATE", "departments", cur.lastrowid, name)
        return cur.lastrowid

    # --- positions ---
    def list_positions(self):
        return self.rows("SELECT p.*, d.name as department_name FROM positions p LEFT JOIN departments d ON d.id=p.department_id ORDER BY p.id DESC")

    def create_position(self, code, name, department_id=None, actor_id=None):
        cur = self.conn.execute(
            "INSERT INTO positions(code,name,department_id,is_active,created_at) VALUES(?,?,?,1,?)",
            (code.strip(), name.strip(), department_id, now_iso()),
        )
        self.audit(actor_id, "CREATE", "positions", cur.lastrowid, name)
        return cur.lastrowid

    # --- employees ---
    def list_employees(self, q: str = ""):
        if q:
            like = f"%{q.strip()}%"
            return self.rows("SELECT e.*, d.name as department_name, p.name as position_name FROM employees e LEFT JOIN departments d ON d.id=e.department_id LEFT JOIN positions p ON p.id=e.position_id WHERE e.code LIKE ? OR e.full_name LIKE ? ORDER BY e.id DESC", (like, like))
        return self.rows("SELECT e.*, d.name as department_name, p.name as position_name FROM employees e LEFT JOIN departments d ON d.id=e.department_id LEFT JOIN positions p ON p.id=e.position_id ORDER BY e.id DESC")

    def get_employee(self, emp_id: int):
        return self.one("SELECT e.*, d.name as department_name, p.name as position_name FROM employees e LEFT JOIN departments d ON d.id=e.department_id LEFT JOIN positions p ON p.id=e.position_id WHERE e.id=?", (emp_id,))

    def create_employee(self, data: dict, actor_id=None):
        now = now_iso()
        cur = self.conn.execute(
            """INSERT INTO employees(code,full_name,gender,dob,phone,email,department_id,position_id,status,hired_date,note,is_active,created_at,updated_at)
                 VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (data['code'].strip(), data['full_name'].strip(), data.get('gender'), data.get('dob'), data.get('phone'), data.get('email'),
             data.get('department_id'), data.get('position_id'), data.get('status','ACTIVE'), data.get('hired_date'), data.get('note'), 1, now, now),
        )
        emp_id = cur.lastrowid
        self.conn.execute("INSERT INTO employee_history(employee_id,action,detail,created_at,created_by) VALUES(?,?,?,?,?)",
                          (emp_id, 'CREATE', f"Tạo nhân viên {data['code']}", now, actor_id))
        self.audit(actor_id, 'CREATE', 'employees', emp_id, data['code'])
        return emp_id

    def update_employee(self, emp_id: int, data: dict, actor_id=None):
        now = now_iso()
        self.conn.execute(
            """UPDATE employees SET full_name=?,gender=?,dob=?,phone=?,email=?,department_id=?,position_id=?,status=?,hired_date=?,note=?,updated_at=? WHERE id=?""",
            (data['full_name'].strip(), data.get('gender'), data.get('dob'), data.get('phone'), data.get('email'),
             data.get('department_id'), data.get('position_id'), data.get('status','ACTIVE'), data.get('hired_date'), data.get('note'), now, emp_id),
        )
        self.conn.execute("INSERT INTO employee_history(employee_id,action,detail,created_at,created_by) VALUES(?,?,?,?,?)",
                          (emp_id, 'UPDATE', 'Cập nhật hồ sơ', now, actor_id))
        self.audit(actor_id, 'UPDATE', 'employees', emp_id, None)

    # --- equipment categories/warehouses ---
    def list_categories(self):
        return self.rows("SELECT * FROM equipment_categories ORDER BY id DESC")
    def create_category(self, code, name, actor_id=None):
        cur = self.conn.execute("INSERT INTO equipment_categories(code,name) VALUES(?,?)", (code.strip(), name.strip()))
        self.audit(actor_id,'CREATE','equipment_categories',cur.lastrowid,name)
        return cur.lastrowid
    def list_warehouses(self):
        return self.rows("SELECT * FROM warehouses ORDER BY id DESC")
    def create_warehouse(self, code, name, location=None, actor_id=None):
        cur = self.conn.execute("INSERT INTO warehouses(code,name,location) VALUES(?,?,?)", (code.strip(), name.strip(), location))
        self.audit(actor_id,'CREATE','warehouses',cur.lastrowid,name)
        return cur.lastrowid

    # --- equipment ---
    def list_equipment(self, q=''):
        base = "SELECT e.*, c.name as category_name FROM equipment e LEFT JOIN equipment_categories c ON c.id=e.category_id"
        if q:
            like=f"%{q.strip()}%"
            return self.rows(base+" WHERE e.code LIKE ? OR e.name LIKE ? ORDER BY e.id DESC", (like,like))
        return self.rows(base+" ORDER BY e.id DESC")
    def create_equipment(self, data: dict, actor_id=None):
        now=now_iso()
        cur=self.conn.execute(
            """INSERT INTO equipment(code,name,category_id,unit,serial_number,tracking_mode,status,note,created_at,updated_at)
                 VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (data['code'].strip(), data['name'].strip(), data.get('category_id'), data.get('unit','cái'), data.get('serial_number'),
             data.get('tracking_mode','QUANTITY'), data.get('status','IN_STOCK'), data.get('note'), now, now)
        )
        self.audit(actor_id,'CREATE','equipment',cur.lastrowid,data['code'])
        return cur.lastrowid

    # --- stock / inventory ---
    def get_balance(self, equipment_id: int, warehouse_id: int) -> int:
        r = self.one("SELECT quantity FROM stock_balances WHERE equipment_id=? AND warehouse_id=?", (equipment_id, warehouse_id))
        return int(r['quantity']) if r else 0

    def _apply_balance_delta(self, equipment_id: int, warehouse_id: int, delta: int):
        r = self.one("SELECT quantity FROM stock_balances WHERE equipment_id=? AND warehouse_id=?", (equipment_id, warehouse_id))
        if r is None:
            new_qty = delta
            if new_qty < 0:
                raise ValueError("Tồn kho không đủ")
            self.conn.execute("INSERT INTO stock_balances(equipment_id,warehouse_id,quantity) VALUES(?,?,?)", (equipment_id, warehouse_id, new_qty))
        else:
            new_qty = int(r['quantity']) + delta
            if new_qty < 0:
                raise ValueError("Tồn kho không đủ")
            self.conn.execute("UPDATE stock_balances SET quantity=? WHERE equipment_id=? AND warehouse_id=?", (new_qty, equipment_id, warehouse_id))
        return new_qty

    def record_stock_in(self, equipment_id, warehouse_id, quantity, note='', actor_id=None, ref_code=None, unit_cost=0):
        if quantity <= 0: raise ValueError("Số lượng phải > 0")
        self._apply_balance_delta(equipment_id, warehouse_id, quantity)
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('IN',?,?,?,NULL,?,?,?,?,?)""", (ref_code, equipment_id, warehouse_id, quantity, unit_cost, note, now_iso(), actor_id))
        self.audit(actor_id,'STOCK_IN','equipment',equipment_id,f"wh={warehouse_id} qty={quantity}")

    def record_stock_out(self, equipment_id, warehouse_id, quantity, note='', actor_id=None, ref_code=None, employee_id=None):
        if quantity <= 0: raise ValueError("Số lượng phải > 0")
        self._apply_balance_delta(equipment_id, warehouse_id, -quantity)
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('OUT',?,?,?,?,?,0,?,?,?)""", (ref_code, equipment_id, warehouse_id, employee_id, -abs(quantity), note, now_iso(), actor_id))
        self.audit(actor_id,'STOCK_OUT','equipment',equipment_id,f"wh={warehouse_id} qty={quantity}")

    def adjust_stock(self, equipment_id, warehouse_id, new_quantity, note='', actor_id=None):
        if new_quantity < 0: raise ValueError("Số lượng không được âm")
        old = self.get_balance(equipment_id, warehouse_id)
        delta = new_quantity - old
        self._apply_balance_delta(equipment_id, warehouse_id, delta)
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('ADJUST',?,?,?,NULL,?,0,?,?,?)""", (None, equipment_id, warehouse_id, delta, f"Điều chỉnh {old}->{new_quantity}. {note}", now_iso(), actor_id))
        self.audit(actor_id,'STOCK_ADJUST','equipment',equipment_id,f"wh={warehouse_id} {old}->{new_quantity}")
        return delta

    def list_movements(self, limit=200):
        return self.rows("""
            SELECT m.*, e.code as equipment_code, e.name as equipment_name, w.name as warehouse_name, emp.full_name as employee_name
            FROM stock_movements m
            JOIN equipment e ON e.id=m.equipment_id
            LEFT JOIN warehouses w ON w.id=m.warehouse_id
            LEFT JOIN employees emp ON emp.id=m.employee_id
            ORDER BY m.id DESC LIMIT ?""", (limit,))

    def list_balances(self):
        return self.rows("""
            SELECT b.equipment_id,b.warehouse_id,b.quantity,e.code as equipment_code,e.name as equipment_name,w.name as warehouse_name
            FROM stock_balances b
            JOIN equipment e ON e.id=b.equipment_id
            JOIN warehouses w ON w.id=b.warehouse_id
            ORDER BY w.name,e.name""")

    # --- assignments ---
    def create_assignment(self, code, employee_id, equipment_id, warehouse_id, quantity, assigned_date, due_date=None, note='', actor_id=None):
        if quantity <= 0: raise ValueError("Số lượng phải > 0")
        # must have stock
        self._apply_balance_delta(equipment_id, warehouse_id, -quantity)
        cur = self.conn.execute(
            """INSERT INTO assignments(code,employee_id,equipment_id,warehouse_id,quantity,assigned_date,due_date,status,note,created_at,created_by)
                 VALUES(?,?,?,?,?,?,?,'ASSIGNED',?,?,?)""",
            (code.strip(), employee_id, equipment_id, warehouse_id, quantity, assigned_date, due_date, note, now_iso(), actor_id)
        )
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('ASSIGN',?,?,?,?,?,0,?,?,?)""", (code, equipment_id, warehouse_id, employee_id, quantity, note, now_iso(), actor_id))
        self.audit(actor_id,'ASSIGN','assignments',cur.lastrowid,code)
        return cur.lastrowid

    def list_assignments(self, status=None):
        q = """SELECT a.*, e.full_name as employee_name, eq.code as equipment_code, eq.name as equipment_name, w.name as warehouse_name,
            COALESCE((SELECT SUM(quantity) FROM assignment_returns r WHERE r.assignment_id=a.id),0) as returned_qty
            FROM assignments a
            JOIN employees e ON e.id=a.employee_id
            JOIN equipment eq ON eq.id=a.equipment_id
            JOIN warehouses w ON w.id=a.warehouse_id"""
        if status:
            return self.rows(q+" WHERE a.status=? ORDER BY a.id DESC", (status,))
        return self.rows(q+" ORDER BY a.id DESC")

    def get_assignment(self, assignment_id: int):
        rows = self.list_assignments()
        for r in rows:
            if r['id'] == assignment_id: return r
        return None

    def return_assignment(self, assignment_id: int, quantity: int, return_date: str, condition_note='', actor_id=None):
        if quantity <= 0: raise ValueError("Số lượng phải > 0")
        a = self.one("SELECT * FROM assignments WHERE id=?", (assignment_id,))
        if not a: raise ValueError("Phiếu cấp phát không tồn tại")
        returned = self.one("SELECT COALESCE(SUM(quantity),0) as q FROM assignment_returns WHERE assignment_id=?", (assignment_id,))['q']
        remaining = int(a['quantity']) - int(returned)
        if quantity > remaining:
            raise ValueError(f"Số lượng trả vượt quá số đang giữ ({remaining})")
        # add back to warehouse
        self._apply_balance_delta(a['equipment_id'], a['warehouse_id'], quantity)
        self.conn.execute("INSERT INTO assignment_returns(assignment_id,quantity,return_date,condition_note,created_at,created_by) VALUES(?,?,?,?,?,?)",
                          (assignment_id, quantity, return_date, condition_note, now_iso(), actor_id))
        new_returned = int(returned) + quantity
        new_status = 'RETURNED' if new_returned >= int(a['quantity']) else 'PARTIAL_RETURNED'
        self.conn.execute("UPDATE assignments SET status=? WHERE id=?", (new_status, assignment_id))
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('RETURN',?,?,?,?,?,0,?,?,?)""", (a['code'], a['equipment_id'], a['warehouse_id'], a['employee_id'], quantity, condition_note, now_iso(), actor_id))
        self.audit(actor_id,'RETURN','assignments',assignment_id,f"qty={quantity}")

    # --- maintenance ---
    def list_maintenance(self):
        return self.rows("""SELECT m.*, e.code as equipment_code, e.name as equipment_name FROM maintenance_records m
            JOIN equipment e ON e.id=m.equipment_id ORDER BY m.id DESC""")
    def create_maintenance(self, data: dict, actor_id=None):
        cur=self.conn.execute("""INSERT INTO maintenance_records(code,equipment_id,maintenance_type,description,status,cost,requested_date,completed_date,created_at,created_by)
            VALUES(?,?,?,?,?,?,?,?,?,?)""", (data['code'].strip(), data['equipment_id'], data.get('maintenance_type','MAINTENANCE'), data.get('description'), data.get('status','OPEN'), data.get('cost',0), data['requested_date'], data.get('completed_date'), now_iso(), actor_id))
        self.audit(actor_id,'CREATE','maintenance_records',cur.lastrowid,data['code'])
        return cur.lastrowid
    def update_maintenance_status(self, rec_id, status, completed_date=None, actor_id=None):
        self.conn.execute("UPDATE maintenance_records SET status=?, completed_date=? WHERE id=?", (status, completed_date, rec_id))
        self.audit(actor_id,'UPDATE','maintenance_records',rec_id,status)

    # --- transfers / disposals ---
    def list_transfers(self):
        return self.rows("""SELECT t.*, e.code as equipment_code,e.name as equipment_name, fw.name as from_name, tw.name as to_name
            FROM transfers t JOIN equipment e ON e.id=t.equipment_id
            JOIN warehouses fw ON fw.id=t.from_warehouse_id JOIN warehouses tw ON tw.id=t.to_warehouse_id ORDER BY t.id DESC""")
    def create_transfer(self, code, equipment_id, from_wh, to_wh, quantity, transfer_date, note='', actor_id=None):
        if quantity <= 0: raise ValueError('Số lượng phải > 0')
        if from_wh == to_wh: raise ValueError('Kho nguồn và kho đích phải khác nhau')
        self._apply_balance_delta(equipment_id, from_wh, -quantity)
        self._apply_balance_delta(equipment_id, to_wh, quantity)
        cur = self.conn.execute("""INSERT INTO transfers(code,equipment_id,from_warehouse_id,to_warehouse_id,quantity,transfer_date,note,created_at,created_by)
            VALUES(?,?,?,?,?,?,?,?,?)""", (code.strip(), equipment_id, from_wh, to_wh, quantity, transfer_date, note, now_iso(), actor_id))
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('TRANSFER_OUT',?,?,?,?,NULL,?,0,?,?,?)""", (code, equipment_id, from_wh, -abs(quantity), f'Điều chuyển đến kho {to_wh}. {note}', now_iso(), actor_id))
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('TRANSFER_IN',?,?,?,?,NULL,?,0,?,?,?)""", (code, equipment_id, to_wh, abs(quantity), f'Điều chuyển từ kho {from_wh}. {note}', now_iso(), actor_id))
        self.audit(actor_id,'TRANSFER','transfers',cur.lastrowid,code)
        return cur.lastrowid

    def list_disposals(self):
        return self.rows("""SELECT d.*, e.code as equipment_code,e.name as equipment_name,w.name as warehouse_name
            FROM disposals d JOIN equipment e ON e.id=d.equipment_id LEFT JOIN warehouses w ON w.id=d.warehouse_id ORDER BY d.id DESC""")
    def create_disposal(self, code, equipment_id, warehouse_id, quantity, disposal_date, reason='', approved_by='', actor_id=None):
        if quantity <= 0: raise ValueError('Số lượng phải > 0')
        if warehouse_id:
            self._apply_balance_delta(equipment_id, warehouse_id, -quantity)
        cur = self.conn.execute("""INSERT INTO disposals(code,equipment_id,warehouse_id,quantity,disposal_date,reason,approved_by,created_at,created_by)
            VALUES(?,?,?,?,?,?,?,?,?)""", (code.strip(), equipment_id, warehouse_id, quantity, disposal_date, reason, approved_by, now_iso(), actor_id))
        self.conn.execute("""INSERT INTO stock_movements(movement_type,ref_code,equipment_id,warehouse_id,employee_id,quantity,unit_cost,note,created_at,created_by)
            VALUES('DISPOSAL',?,?,?,?,NULL,?,0,?,?,?)""", (code, equipment_id, warehouse_id, -abs(quantity), reason, now_iso(), actor_id))
        self.audit(actor_id,'DISPOSAL','disposals',cur.lastrowid,code)
        return cur.lastrowid

    # --- audit / dashboard ---
    def list_audit(self, limit=200):
        return self.rows("""SELECT a.*, u.username FROM audit_logs a LEFT JOIN users u ON u.id=a.user_id ORDER BY a.id DESC LIMIT ?""", (limit,))

    def dashboard_counts(self):
        def c(sql): return self.one(sql)['c']
        return {
            'employees': c("SELECT COUNT(*) as c FROM employees WHERE is_active=1"),
            'departments': c("SELECT COUNT(*) as c FROM departments WHERE is_active=1"),
            'equipment': c("SELECT COUNT(*) as c FROM equipment"),
            'warehouses': c("SELECT COUNT(*) as c FROM warehouses"),
            'assignments_active': c("SELECT COUNT(*) as c FROM assignments WHERE status IN ('ASSIGNED','PARTIAL_RETURNED')"),
            'maintenance_open': c("SELECT COUNT(*) as c FROM maintenance_records WHERE status IN ('OPEN','IN_PROGRESS')"),
            'transfers': c("SELECT COUNT(*) as c FROM transfers"),
            'disposals': c("SELECT COUNT(*) as c FROM disposals"),
        }
