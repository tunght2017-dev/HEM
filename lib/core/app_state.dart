import 'package:flutter/foundation.dart';
import '../db/app_db.dart';
import '../repositories/repo.dart';

class AppState extends ChangeNotifier {
  final AppDb db = AppDb();
  late Repo repo;
  bool ready = false;
  Map<String, Object?>? currentUser;
  String? lastError;

  Future<void> init() async {
    await db.open();
    repo = Repo(db);
    await repo.seedDefaults();
    ready = true;
    notifyListeners();
  }

  void setUser(Map<String, Object?>? user) {
    currentUser = user;
    notifyListeners();
  }

  Future<void> logout() async {
    currentUser = null;
    notifyListeners();
  }
}
