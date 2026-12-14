SCHEMA_SQL = r"""
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS roles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  full_name TEXT NOT NULL,
  role_id INTEGER NOT NULL REFERENCES roles(id),
  is_active INTEGER NOT NULL DEFAULT 1,
  must_change_password INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS departments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  parent_id INTEGER REFERENCES departments(id),
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS positions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  department_id INTEGER REFERENCES departments(id),
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS employees (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  full_name TEXT NOT NULL,
  gender TEXT,
  dob TEXT,
  phone TEXT,
  email TEXT,
  department_id INTEGER REFERENCES departments(id),
  position_id INTEGER REFERENCES positions(id),
  status TEXT NOT NULL DEFAULT 'ACTIVE',
  hired_date TEXT,
  note TEXT,
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS employee_history (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  employee_id INTEGER NOT NULL REFERENCES employees(id),
  action TEXT NOT NULL,
  detail TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS equipment_categories (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS warehouses (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  location TEXT
);

CREATE TABLE IF NOT EXISTS equipment (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  category_id INTEGER REFERENCES equipment_categories(id),
  unit TEXT NOT NULL DEFAULT 'cái',
  serial_number TEXT,
  tracking_mode TEXT NOT NULL DEFAULT 'QUANTITY', -- QUANTITY or SERIAL (assumption D-003 provisional)
  status TEXT NOT NULL DEFAULT 'IN_STOCK',
  note TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stock_movements (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  movement_type TEXT NOT NULL, -- IN, OUT, ADJUST, ASSIGN, RETURN
  ref_code TEXT,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER REFERENCES warehouses(id),
  employee_id INTEGER REFERENCES employees(id),
  quantity INTEGER NOT NULL,
  unit_cost REAL DEFAULT 0,
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS stock_balances (
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  quantity INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (equipment_id, warehouse_id)
);

CREATE TABLE IF NOT EXISTS assignments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  employee_id INTEGER NOT NULL REFERENCES employees(id),
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  quantity INTEGER NOT NULL,
  assigned_date TEXT NOT NULL,
  due_date TEXT,
  status TEXT NOT NULL DEFAULT 'ASSIGNED', -- ASSIGNED, PARTIAL_RETURNED, RETURNED
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS assignment_returns (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  assignment_id INTEGER NOT NULL REFERENCES assignments(id),
  quantity INTEGER NOT NULL,
  return_date TEXT NOT NULL,
  condition_note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS maintenance_records (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  maintenance_type TEXT NOT NULL, -- MAINTENANCE or REPAIR
  description TEXT,
  status TEXT NOT NULL DEFAULT 'OPEN', -- OPEN, IN_PROGRESS, DONE, CANCELED
  cost REAL DEFAULT 0,
  requested_date TEXT NOT NULL,
  completed_date TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS stocktakes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  stocktake_date TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'DRAFT',
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS stocktake_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  stocktake_id INTEGER NOT NULL REFERENCES stocktakes(id),
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  system_qty INTEGER NOT NULL,
  actual_qty INTEGER NOT NULL,
  diff_qty INTEGER NOT NULL,
  note TEXT
);

CREATE TABLE IF NOT EXISTS audit_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER REFERENCES users(id),
  action TEXT NOT NULL,
  entity TEXT NOT NULL,
  entity_id TEXT,
  detail TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS transfers (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  from_warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  to_warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  quantity INTEGER NOT NULL,
  transfer_date TEXT NOT NULL,
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS disposals (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER REFERENCES warehouses(id),
  quantity INTEGER NOT NULL,
  disposal_date TEXT NOT NULL,
  reason TEXT,
  approved_by TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
);

CREATE INDEX IF NOT EXISTS idx_emp_code ON employees(code);
CREATE INDEX IF NOT EXISTS idx_emp_dept ON employees(department_id);
CREATE INDEX IF NOT EXISTS idx_eq_code ON equipment(code);
CREATE INDEX IF NOT EXISTS idx_mov_eq ON stock_movements(equipment_id);
CREATE INDEX IF NOT EXISTS idx_mov_wh ON stock_movements(warehouse_id);
CREATE INDEX IF NOT EXISTS idx_asg_emp ON assignments(employee_id);
CREATE INDEX IF NOT EXISTS idx_asg_status ON assignments(status);
CREATE INDEX IF NOT EXISTS idx_audit_entity ON audit_logs(entity, entity_id);
"""
