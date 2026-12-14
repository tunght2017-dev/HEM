import 'package:flutter/material.dart';
import '../../core/app_state.dart';
import 'home_shell.dart';

class LoginScreen extends StatefulWidget {
  final AppState appState;
  const LoginScreen({super.key, required this.appState});
  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  final u = TextEditingController(text: 'admin');
  final p = TextEditingController();
  String? err;
  bool loading = false;

  Future<void> _login() async {
    setState(() { loading = true; err = null; });
    try {
      final user = await widget.appState.repo.login(u.text, p.text);
      if (user == null) {
        setState(() { err = 'Sai tên đăng nhập hoặc mật khẩu'; });
      } else {
        widget.appState.setUser(user);
        if (!mounted) return;
        Navigator.of(context).pushReplacement(MaterialPageRoute(builder: (_) => HomeShell(appState: widget.appState)));
      }
    } catch (e) {
      setState(() { err = e.toString(); });
    } finally {
      if (mounted) setState(() { loading = false; });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 420),
          child: Card(
            margin: const EdgeInsets.all(24),
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                const Text('HEM', style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold, color: Color(0xFF123A63))),
                const SizedBox(height: 8),
                const Text('Quản lý Nhân sự & Thiết bị (offline)'),
                const SizedBox(height: 20),
                TextField(controller: u, decoration: const InputDecoration(labelText: 'Tên đăng nhập', border: OutlineInputBorder())),
                const SizedBox(height: 12),
                TextField(controller: p, obscureText: true, decoration: const InputDecoration(labelText: 'Mật khẩu', border: OutlineInputBorder())),
                if (err != null) Padding(padding: const EdgeInsets.only(top: 10), child: Text(err!, style: const TextStyle(color: Colors.red))),
                const SizedBox(height: 16),
                FilledButton(onPressed: loading ? null : _login, child: Text(loading ? 'Đang đăng nhập...' : 'Đăng nhập')),
                const SizedBox(height: 12),
                const Text('Mặc định: admin / Admin@123 (đổi mật khẩu lần đầu)', style: TextStyle(fontSize: 12, color: Colors.black54)),
              ]),
            ),
          ),
        ),
      ),
    );
  }
}
