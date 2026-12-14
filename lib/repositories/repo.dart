import 'package:sqflite/sqflite.dart';
import '../db/app_db.dart';
import '../core/security.dart';

class Repo {
  final AppDb appDb;
  Database get db => appDb.db;
  Repo(this.appDb);

  String _now() => DateTime.now().toUtc().toIso8601String();

  Future<void> seedDefaults() async {
    final roleCount = Sqflite.firstIntValue(await db.rawQuery('SELECT COUNT(*) FROM roles')) ?? 0;
    if (roleCount == 0) {
      for (final r in [
        {'code': 'ADMIN', 'name': 'Quản trị viên'},
        {'code': 'MANAGER', 'name': 'Quản lý'},
        {'code': 'STAFF', 'name': 'Nhân viên'},
        {'code': 'VIEWER', 'name': 'Chỉ xem'},
      ]) {
        await db.insert('roles', r);
      }
    }
    final userCount = Sqflite.firstIntValue(await db.rawQuery('SELECT COUNT(*) FROM users')) ?? 0;
    if (userCount == 0) {
      final role = await db.query('roles', where: 'code=?', whereArgs: ['ADMIN'], limit: 1);
      await db.insert('users', {
        'username': 'admin',
        'password_hash': Security.hashPassword('Admin@123'),
        'full_name': 'Quản trị viên',
        'role_id': role.first['id'],
        'is_active': 1,
        'must_change_password': 1,
        'created_at': _now(),
      });
    }
    final wh = Sqflite.firstIntValue(await db.rawQuery('SELECT COUNT(*) FROM warehouses')) ?? 0;
    if (wh == 0) {
      await db.insert('warehouses', {'code': 'KHO-CHINH', 'name': 'Kho chính', 'location': 'Mặc định'});
    }
    final cat = Sqflite.firstIntValue(await db.rawQuery('SELECT COUNT(*) FROM equipment_categories')) ?? 0;
    if (cat == 0) {
      await db.insert('equipment_categories', {'code': 'TB-CHUNG', 'name': 'Thiết bị chung'});
    }
  }

  Future<Map<String, Object?>?> login(String username, String password) async {
    final rows = await db.rawQuery('''
SELECT u.*, r.code as role_code, r.name as role_name
FROM users u JOIN roles r ON r.id=u.role_id
WHERE u.username=? LIMIT 1''', [username.trim()]);
    if (rows.isEmpty) return null;
    final u = rows.first;
    if ((u['is_active'] as int? ?? 0) != 1) throw Exception('Tài khoản đã bị khóa');
    if (!Security.verifyPassword(password, u['password_hash'] as String)) return null;
    await audit(u['id'] as int?, 'LOGIN', 'users', '${u['id']}', 'Đăng nhập');
    return u;
  }

  Future<void> changePassword(int userId, String oldPass, String newPass) async {
    final rows = await db.query('users', where: 'id=?', whereArgs: [userId], limit: 1);
    if (rows.isEmpty) throw Exception('Tài khoản không tồn tại');
    final u = rows.first;
    if (!Security.verifyPassword(oldPass, u['password_hash'] as String)) {
      throw Exception('Mật khẩu cũ không đúng');
    }
    await db.update('users', {
      'password_hash': Security.hashPassword(newPass),
      'must_change_password': 0,
    }, where: 'id=?', whereArgs: [userId]);
    await audit(userId, 'CHANGE_PASSWORD', 'users', '$userId', null);
  }

  Future<void> audit(int? userId, String action, String entity, String? entityId, String? detail) async {
    await db.insert('audit_logs', {
      'user_id': userId,
      'action': action,
      'entity': entity,
      'entity_id': entityId,
      'detail': detail,
      'created_at': _now(),
    });
  }

  Future<List<Map<String, Object?>>> list(String table, {String? orderBy}) =>
      db.query(table, orderBy: orderBy ?? 'id DESC');

  Future<List<Map<String, Object?>>> query(String sql, [List<Object?> args = const []]) => db.rawQuery(sql, args);

  Future<int> insert(String table, Map<String, Object?> data, {int? actorId, String? auditEntity}) async {
    final id = await db.insert(table, data);
    if (auditEntity != null) await audit(actorId, 'CREATE', auditEntity, '$id', null);
    return id;
  }

  Future<void> update(String table, Map<String, Object?> data, int id, {int? actorId, String? auditEntity}) async {
    await db.update(table, data, where: 'id=?', whereArgs: [id]);
    if (auditEntity != null) await audit(actorId, 'UPDATE', auditEntity, '$id', null);
  }

  Future<void> deleteById(String table, int id, {int? actorId, String? auditEntity}) async {
    await db.delete(table, where: 'id=?', whereArgs: [id]);
    if (auditEntity != null) await audit(actorId, 'DELETE', auditEntity, '$id', null);
  }

  Future<Map<String, int>> dashboardCounts() async {
    Future<int> c(String sql) async => Sqflite.firstIntValue(await db.rawQuery(sql)) ?? 0;
    return {
      'employees': await c("SELECT COUNT(*) FROM employees WHERE is_active=1"),
      'departments': await c("SELECT COUNT(*) FROM departments WHERE is_active=1"),
      'equipment': await c("SELECT COUNT(*) FROM equipment"),
      'warehouses': await c("SELECT COUNT(*) FROM warehouses"),
      'assignments_active': await c("SELECT COUNT(*) FROM assignments WHERE status IN ('ASSIGNED','PARTIAL_RETURNED')"),
      'maintenance_open': await c("SELECT COUNT(*) FROM maintenance_records WHERE status IN ('OPEN','IN_PROGRESS')"),
      'transfers': await c("SELECT COUNT(*) FROM transfers"),
      'disposals': await c("SELECT COUNT(*) FROM disposals"),
    };
  }

  // stock
  Future<int> getBalance(int equipmentId, int warehouseId) async {
    final r = await db.query('stock_balances', columns: ['quantity'], where: 'equipment_id=? AND warehouse_id=?', whereArgs: [equipmentId, warehouseId]);
    if (r.isEmpty) return 0;
    return (r.first['quantity'] as int?) ?? 0;
  }

  Future<void> _applyDeltaTxn(Transaction txn, int equipmentId, int warehouseId, int delta) async {
    final r = await txn.query('stock_balances', where: 'equipment_id=? AND warehouse_id=?', whereArgs: [equipmentId, warehouseId]);
    final old = r.isEmpty ? 0 : (r.first['quantity'] as int? ?? 0);
    final next = old + delta;
    if (next < 0) throw Exception('Tồn kho không đủ');
    if (r.isEmpty) {
      await txn.insert('stock_balances', {'equipment_id': equipmentId, 'warehouse_id': warehouseId, 'quantity': next});
    } else {
      await txn.update('stock_balances', {'quantity': next}, where: 'equipment_id=? AND warehouse_id=?', whereArgs: [equipmentId, warehouseId]);
    }
  }

  Future<void> stockIn({required int equipmentId, required int warehouseId, required int qty, String? note, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    await db.transaction((txn) async {
      await _applyDeltaTxn(txn, equipmentId, warehouseId, qty);
      await txn.insert('stock_movements', {
        'movement_type': 'IN', 'ref_code': null, 'equipment_id': equipmentId, 'warehouse_id': warehouseId,
        'employee_id': null, 'quantity': qty, 'note': note, 'created_at': _now(), 'created_by': actorId,
      });
    });
    await audit(actorId, 'STOCK_IN', 'equipment', '$equipmentId', 'wh=$warehouseId qty=$qty');
  }

  Future<void> stockOut({required int equipmentId, required int warehouseId, required int qty, String? note, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    await db.transaction((txn) async {
      await _applyDeltaTxn(txn, equipmentId, warehouseId, -qty);
      await txn.insert('stock_movements', {
        'movement_type': 'OUT', 'ref_code': null, 'equipment_id': equipmentId, 'warehouse_id': warehouseId,
        'employee_id': null, 'quantity': -qty, 'note': note, 'created_at': _now(), 'created_by': actorId,
      });
    });
    await audit(actorId, 'STOCK_OUT', 'equipment', '$equipmentId', 'wh=$warehouseId qty=$qty');
  }

  Future<void> createAssignment({required String code, required int employeeId, required int equipmentId, required int warehouseId, required int qty, required String assignedDate, String? note, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    await db.transaction((txn) async {
      await _applyDeltaTxn(txn, equipmentId, warehouseId, -qty);
      await txn.insert('assignments', {
        'code': code.trim(), 'employee_id': employeeId, 'equipment_id': equipmentId, 'warehouse_id': warehouseId,
        'quantity': qty, 'assigned_date': assignedDate, 'status': 'ASSIGNED', 'note': note, 'created_at': _now(), 'created_by': actorId,
      });
      await txn.insert('stock_movements', {
        'movement_type': 'ASSIGN', 'ref_code': code, 'equipment_id': equipmentId, 'warehouse_id': warehouseId,
        'employee_id': employeeId, 'quantity': -qty, 'note': note, 'created_at': _now(), 'created_by': actorId,
      });
    });
    await audit(actorId, 'ASSIGN', 'assignments', null, code);
  }

  Future<void> returnAssignment({required int assignmentId, required int qty, required String returnDate, String? conditionNote, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    await db.transaction((txn) async {
      final rows = await txn.query('assignments', where: 'id=?', whereArgs: [assignmentId], limit: 1);
      if (rows.isEmpty) throw Exception('Phiếu cấp phát không tồn tại');
      final a = rows.first;
      final ret = Sqflite.firstIntValue(await txn.rawQuery('SELECT COALESCE(SUM(quantity),0) FROM assignment_returns WHERE assignment_id=?', [assignmentId])) ?? 0;
      final remaining = (a['quantity'] as int) - ret;
      if (qty > remaining) throw Exception('Số lượng trả vượt quá số đang giữ ($remaining)');
      await _applyDeltaTxn(txn, a['equipment_id'] as int, a['warehouse_id'] as int, qty);
      await txn.insert('assignment_returns', {
        'assignment_id': assignmentId, 'quantity': qty, 'return_date': returnDate, 'condition_note': conditionNote, 'created_at': _now(), 'created_by': actorId,
      });
      final newRet = ret + qty;
      final status = newRet >= (a['quantity'] as int) ? 'RETURNED' : 'PARTIAL_RETURNED';
      await txn.update('assignments', {'status': status}, where: 'id=?', whereArgs: [assignmentId]);
      await txn.insert('stock_movements', {
        'movement_type': 'RETURN', 'ref_code': a['code'], 'equipment_id': a['equipment_id'], 'warehouse_id': a['warehouse_id'],
        'employee_id': a['employee_id'], 'quantity': qty, 'note': conditionNote, 'created_at': _now(), 'created_by': actorId,
      });
    });
    await audit(actorId, 'RETURN', 'assignments', '$assignmentId', 'qty=$qty');
  }

  Future<void> createTransfer({required String code, required int equipmentId, required int fromWh, required int toWh, required int qty, required String date, String? note, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    if (fromWh == toWh) throw Exception('Kho nguồn và kho đích phải khác nhau');
    await db.transaction((txn) async {
      await _applyDeltaTxn(txn, equipmentId, fromWh, -qty);
      await _applyDeltaTxn(txn, equipmentId, toWh, qty);
      await txn.insert('transfers', {
        'code': code.trim(), 'equipment_id': equipmentId, 'from_warehouse_id': fromWh, 'to_warehouse_id': toWh,
        'quantity': qty, 'transfer_date': date, 'note': note, 'created_at': _now(), 'created_by': actorId,
      });
      await txn.insert('stock_movements', {'movement_type': 'TRANSFER_OUT', 'ref_code': code, 'equipment_id': equipmentId, 'warehouse_id': fromWh, 'employee_id': null, 'quantity': -qty, 'note': note, 'created_at': _now(), 'created_by': actorId});
      await txn.insert('stock_movements', {'movement_type': 'TRANSFER_IN', 'ref_code': code, 'equipment_id': equipmentId, 'warehouse_id': toWh, 'employee_id': null, 'quantity': qty, 'note': note, 'created_at': _now(), 'created_by': actorId});
    });
    await audit(actorId, 'TRANSFER', 'transfers', null, code);
  }

  Future<void> createDisposal({required String code, required int equipmentId, int? warehouseId, required int qty, required String date, String? reason, String? approvedBy, int? actorId}) async {
    if (qty <= 0) throw Exception('Số lượng phải > 0');
    await db.transaction((txn) async {
      if (warehouseId != null) await _applyDeltaTxn(txn, equipmentId, warehouseId, -qty);
      await txn.insert('disposals', {
        'code': code.trim(), 'equipment_id': equipmentId, 'warehouse_id': warehouseId, 'quantity': qty, 'disposal_date': date,
        'reason': reason, 'approved_by': approvedBy, 'created_at': _now(), 'created_by': actorId,
      });
      await txn.insert('stock_movements', {'movement_type': 'DISPOSAL', 'ref_code': code, 'equipment_id': equipmentId, 'warehouse_id': warehouseId, 'employee_id': null, 'quantity': -qty, 'note': reason, 'created_at': _now(), 'created_by': actorId});
    });
    await audit(actorId, 'DISPOSAL', 'disposals', null, code);
  }

  Future<List<Map<String, Object?>>> balances() => db.rawQuery('''
SELECT b.equipment_id,b.warehouse_id,b.quantity,e.code as equipment_code,e.name as equipment_name,w.name as warehouse_name
FROM stock_balances b JOIN equipment e ON e.id=b.equipment_id JOIN warehouses w ON w.id=b.warehouse_id
ORDER BY w.name,e.name''');

  Future<List<Map<String, Object?>>> movements() => db.rawQuery('''
SELECT m.*, e.code as equipment_code,e.name as equipment_name,w.name as warehouse_name
FROM stock_movements m JOIN equipment e ON e.id=m.equipment_id LEFT JOIN warehouses w ON w.id=m.warehouse_id
ORDER BY m.id DESC LIMIT 200''');

  Future<List<Map<String, Object?>>> assignments() => db.rawQuery('''
SELECT a.*, e.full_name as employee_name, eq.name as equipment_name, eq.code as equipment_code, w.name as warehouse_name,
  COALESCE((SELECT SUM(quantity) FROM assignment_returns r WHERE r.assignment_id=a.id),0) as returned_qty
FROM assignments a
JOIN employees e ON e.id=a.employee_id
JOIN equipment eq ON eq.id=a.equipment_id
JOIN warehouses w ON w.id=a.warehouse_id
ORDER BY a.id DESC''');

  Future<List<Map<String, Object?>>> transfers() => db.rawQuery('''
SELECT t.*, e.name as equipment_name, fw.name as from_name, tw.name as to_name
FROM transfers t JOIN equipment e ON e.id=t.equipment_id
JOIN warehouses fw ON fw.id=t.from_warehouse_id JOIN warehouses tw ON tw.id=t.to_warehouse_id
ORDER BY t.id DESC''');

  Future<List<Map<String, Object?>>> disposals() => db.rawQuery('''
SELECT d.*, e.name as equipment_name, w.name as warehouse_name
FROM disposals d JOIN equipment e ON e.id=d.equipment_id LEFT JOIN warehouses w ON w.id=d.warehouse_id
ORDER BY d.id DESC''');
}
