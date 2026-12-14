import 'package:flutter_test/flutter_test.dart';
import 'package:hem_app/core/security.dart';

void main() {
  test('hash and verify password', () {
    final h = Security.hashPassword('Admin@123');
    expect(Security.verifyPassword('Admin@123', h), true);
    expect(Security.verifyPassword('wrong', h), false);
  });
}
