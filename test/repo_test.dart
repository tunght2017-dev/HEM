import 'dart:io';
import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:hem_app/db/app_db.dart';
import 'package:hem_app/repositories/repo.dart';

void main() {
  sqfliteFfiInit();
  databaseFactory = databaseFactoryFfi;

  test('seed/login/stock/assignment basic flow', () async {
    final dir = await Directory.systemTemp.createTemp('hem_test_');
    final db = AppDb();
    await db.open(dbPath: '${dir.path}/hem.db');
    final repo = Repo(db);
    await repo.seedDefaults();

    final admin = await repo.login('admin', 'Admin@123');
    expect(admin, isNotNull);
    expect(admin!['must_change_password'], 1);

    // change password
    await repo.changePassword(admin['id'] as int, 'Admin@123', 'Admin@456');
    final admin2 = await repo.login('admin', 'Admin@456');
    expect(admin2, isNotNull);
    expect(admin2!['must_change_password'], 0);

    // master data
    final wh = (await repo.list('warehouses')).first;
    final eqId = await repo.insert('equipment', {
      'code': 'TB001',
      'name': 'Laptop',
      'unit': 'cái',
      'status': 'IN_STOCK',
      'created_at': DateTime.now().toUtc().toIso8601String(),
      'updated_at': DateTime.now().toUtc().toIso8601String(),
    });
    await repo.stockIn(equipmentId: eqId, warehouseId: wh['id'] as int, qty: 5, actorId: admin2['id'] as int);
    expect(await repo.getBalance(eqId, wh['id'] as int), 5);

    final empId = await repo.insert('employees', {
      'code': 'NV001', 'full_name': 'Nguyen Van A', 'status': 'ACTIVE', 'is_active': 1,
      'created_at': DateTime.now().toUtc().toIso8601String(), 'updated_at': DateTime.now().toUtc().toIso8601String(),
    });
    await repo.createAssignment(code: 'CP001', employeeId: empId, equipmentId: eqId, warehouseId: wh['id'] as int, qty: 2, assignedDate: '2026-12-14', actorId: admin2['id'] as int);
    expect(await repo.getBalance(eqId, wh['id'] as int), 3);

    final asg = (await repo.assignments()).first;
    await repo.returnAssignment(assignmentId: asg['id'] as int, qty: 1, returnDate: '2026-12-15', actorId: admin2['id'] as int);
    expect(await repo.getBalance(eqId, wh['id'] as int), 4);

    // negative stock guard
    expect(
      () => repo.stockOut(equipmentId: eqId, warehouseId: wh['id'] as int, qty: 999),
      throwsA(isA<Exception>()),
    );

    await db.close();
    await dir.delete(recursive: true);
  });
}
