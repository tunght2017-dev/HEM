import 'dart:convert';
import 'dart:math';
import 'package:crypto/crypto.dart';

class Security {
  static const _algo = 'pbkdf2_sha256';
  static const _iters = 120000;
  static const _len = 32;

  static String hashPassword(String password, {List<int>? salt}) {
    if (password.length < 6) {
      throw Exception('Mật khẩu phải có ít nhất 6 ký tự');
    }
    salt ??= List<int>.generate(16, (_) => Random.secure().nextInt(256));
    final dk = _pbkdf2(password, salt, _iters, _len);
    return '$_algo\$$_iters\$${_hex(salt)}\$${_hex(dk)}';
  }

  static bool verifyPassword(String password, String stored) {
    try {
      final parts = stored.split('\$');
      if (parts.length != 4 || parts[0] != _algo) return false;
      final iters = int.parse(parts[1]);
      final salt = _unhex(parts[2]);
      final expected = _unhex(parts[3]);
      final dk = _pbkdf2(password, salt, iters, expected.length);
      return _constEq(dk, expected);
    } catch (_) {
      return false;
    }
  }

  static List<int> _pbkdf2(String password, List<int> salt, int iters, int dkLen) {
    final hmac = Hmac(sha256, utf8.encode(password));
    final blocks = (dkLen / 32).ceil();
    final out = <int>[];
    for (var i = 1; i <= blocks; i++) {
      var block = hmac.convert([...salt, 0, 0, 0, i]).bytes;
      var u = block;
      for (var j = 1; j < iters; j++) {
        u = hmac.convert(u).bytes;
        block = _xor(block, u);
      }
      out.addAll(block);
    }
    return out.sublist(0, dkLen);
  }

  static List<int> _xor(List<int> a, List<int> b) =>
      List<int>.generate(a.length, (i) => a[i] ^ b[i]);

  static bool _constEq(List<int> a, List<int> b) {
    if (a.length != b.length) return false;
    var r = 0;
    for (var i = 0; i < a.length; i++) {
      r |= a[i] ^ b[i];
    }
    return r == 0;
  }

  static String _hex(List<int> bytes) =>
      bytes.map((b) => b.toRadixString(16).padLeft(2, '0')).join();
  static List<int> _unhex(String s) {
    final out = <int>[];
    for (var i = 0; i < s.length; i += 2) {
      out.add(int.parse(s.substring(i, i + 2), radix: 16));
    }
    return out;
  }
}
