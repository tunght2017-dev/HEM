import 'dart:async';
import 'package:path/path.dart' as p;
import 'package:path_provider/path_provider.dart';
import 'package:sqflite/sqflite.dart';

class AppDb {
  Database? _db;
  Database get db => _db!;

  Future<void> open({String? dbPath}) async {
    String path;
    if (dbPath != null) {
      path = dbPath;
    } else {
      final dir = await getApplicationDocumentsDirectory();
      path = p.join(dir.path, 'hem.db');
    }
    _db = await openDatabase(
      path,
      version: 1,
      onConfigure: (d) async {
        await d.execute('PRAGMA foreign_keys = ON');
      },
      onCreate: _onCreate,
      onUpgrade: _onUpgrade,
    );
  }

  Future<void> close() async {
    await _db?.close();
    _db = null;
  }

  Future<void> _onCreate(Database d, int v) async {
    await _onUpgrade(d, 0, v);
  }

  Future<void> _onUpgrade(Database d, int oldV, int newV) async {
    if (oldV < 1) {
      await d.execute('''
CREATE TABLE roles(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE users(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  full_name TEXT NOT NULL,
  role_id INTEGER NOT NULL REFERENCES roles(id),
  is_active INTEGER NOT NULL DEFAULT 1,
  must_change_password INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE departments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  note TEXT,
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE positions(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  created_at TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE employees(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  full_name TEXT NOT NULL,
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
)''');
      await d.execute('''
CREATE TABLE equipment_categories(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE warehouses(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  location TEXT
)''');
      await d.execute('''
CREATE TABLE equipment(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  category_id INTEGER REFERENCES equipment_categories(id),
  unit TEXT NOT NULL DEFAULT 'cái',
  serial_number TEXT,
  status TEXT NOT NULL DEFAULT 'IN_STOCK',
  note TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
)''');
      await d.execute('''
CREATE TABLE stock_movements(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  movement_type TEXT NOT NULL,
  ref_code TEXT,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER REFERENCES warehouses(id),
  employee_id INTEGER REFERENCES employees(id),
  quantity INTEGER NOT NULL,
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
)''');
      await d.execute('''
CREATE TABLE stock_balances(
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  quantity INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(equipment_id, warehouse_id)
)''');
      await d.execute('''
CREATE TABLE assignments(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  employee_id INTEGER NOT NULL REFERENCES employees(id),
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  warehouse_id INTEGER NOT NULL REFERENCES warehouses(id),
  quantity INTEGER NOT NULL,
  assigned_date TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'ASSIGNED',
  note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
)''');
      await d.execute('''
CREATE TABLE assignment_returns(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  assignment_id INTEGER NOT NULL REFERENCES assignments(id),
  quantity INTEGER NOT NULL,
  return_date TEXT NOT NULL,
  condition_note TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
)''');
      await d.execute('''
CREATE TABLE maintenance_records(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  equipment_id INTEGER NOT NULL REFERENCES equipment(id),
  maintenance_type TEXT NOT NULL,
  description TEXT,
  status TEXT NOT NULL DEFAULT 'OPEN',
  cost REAL DEFAULT 0,
  requested_date TEXT NOT NULL,
  completed_date TEXT,
  created_at TEXT NOT NULL,
  created_by INTEGER REFERENCES users(id)
)''');
      await d.execute('''
CREATE TABLE transfers(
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
)''');
      await d.execute('''
CREATE TABLE disposals(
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
)''');
      await d.execute('''
CREATE TABLE audit_logs(
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER REFERENCES users(id),
  action TEXT NOT NULL,
  entity TEXT NOT NULL,
  entity_id TEXT,
  detail TEXT,
  created_at TEXT NOT NULL
)''');
      await d.execute('CREATE INDEX idx_emp_code ON employees(code)');
      await d.execute('CREATE INDEX idx_eq_code ON equipment(code)');
      await d.execute('CREATE INDEX idx_mov_eq ON stock_movements(equipment_id)');
      await d.execute('CREATE INDEX idx_asg_status ON assignments(status)');
    }
  }
}
