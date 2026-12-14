import 'package:flutter/material.dart';
import '../../core/app_state.dart';
import 'login_screen.dart';
import 'modules.dart';

class HomeShell extends StatefulWidget {
  final AppState appState;
  const HomeShell({super.key, required this.appState});
  @override
  State<HomeShell> createState() => _HomeShellState();
}

class _HomeShellState extends State<HomeShell> {
  int index = 0;

  @override
  Widget build(BuildContext context) {
    final user = widget.appState.currentUser!;
    final mustChange = (user['must_change_password'] as int? ?? 0) == 1;
    final pages = <_NavItem>[
      _NavItem('Tổng quan', Icons.dashboard, DashboardScreen(appState: widget.appState)),
      _NavItem('Nhân viên', Icons.people, EmployeesScreen(appState: widget.appState)),
      _NavItem('Phòng ban', Icons.apartment, DepartmentsScreen(appState: widget.appState)),
      _NavItem('Thiết bị', Icons.devices, EquipmentScreen(appState: widget.appState)),
      _NavItem('Kho/Tồn', Icons.warehouse, StockScreen(appState: widget.appState)),
      _NavItem('Cấp phát', Icons.assignment_turned_in, AssignmentsScreen(appState: widget.appState)),
      _NavItem('Điều chuyển', Icons.swap_horiz, TransfersScreen(appState: widget.appState)),
      _NavItem('Bảo trì', Icons.build, MaintenanceScreen(appState: widget.appState)),
      _NavItem('Thanh lý', Icons.delete_outline, DisposalsScreen(appState: widget.appState)),
      _NavItem('Báo cáo', Icons.bar_chart, ReportsScreen(appState: widget.appState)),
      _NavItem('Nhật ký', Icons.history, AuditScreen(appState: widget.appState)),
    ];
    if (mustChange) {
      return ChangePasswordScreen(appState: widget.appState, forced: true);
    }
    final wide = MediaQuery.of(context).size.width >= 900;
    final content = pages[index].page;
    return Scaffold(
      appBar: AppBar(
        title: Text('HEM - ${pages[index].label}'),
        backgroundColor: const Color(0xFF123A63),
        foregroundColor: Colors.white,
        actions: [
          Center(child: Padding(padding: const EdgeInsets.symmetric(horizontal: 8), child: Text('${user['full_name']} (${user['role_code']})'))),
          IconButton(icon: const Icon(Icons.lock), tooltip: 'Đổi mật khẩu', onPressed: () => Navigator.push(context, MaterialPageRoute(builder: (_) => ChangePasswordScreen(appState: widget.appState)))),
          IconButton(icon: const Icon(Icons.logout), tooltip: 'Đăng xuất', onPressed: () async { await widget.appState.logout(); if (!context.mounted) return; Navigator.of(context).pushReplacement(MaterialPageRoute(builder: (_) => LoginScreen(appState: widget.appState))); }),
        ],
      ),
      drawer: wide ? null : Drawer(child: _navList(pages)),
      body: Row(children: [
        if (wide) SizedBox(width: 260, child: Material(elevation: 1, child: _navList(pages))),
        Expanded(child: content),
      ]),
    );
  }

  Widget _navList(List<_NavItem> pages) {
    return ListView(children: [
      const DrawerHeader(decoration: BoxDecoration(color: Color(0xFF123A63)), child: Align(alignment: Alignment.bottomLeft, child: Text('HEM\nQuản lý Nhân sự & Thiết bị', style: TextStyle(color: Colors.white, fontSize: 18)))),
      for (var i = 0; i < pages.length; i++)
        ListTile(leading: Icon(pages[i].icon), title: Text(pages[i].label), selected: i == index, onTap: () { setState(() => index = i); Navigator.of(context).maybePop(); }),
    ]);
  }
}

class _NavItem { final String label; final IconData icon; final Widget page; _NavItem(this.label, this.icon, this.page); }

class ChangePasswordScreen extends StatefulWidget {
  final AppState appState; final bool forced;
  const ChangePasswordScreen({super.key, required this.appState, this.forced = false});
  @override State<ChangePasswordScreen> createState() => _ChangePasswordScreenState();
}
class _ChangePasswordScreenState extends State<ChangePasswordScreen> {
  final oldC = TextEditingController(); final newC = TextEditingController(); final new2C = TextEditingController();
  String? msg; bool err = false;
  @override Widget build(BuildContext context) {
    return Scaffold(appBar: widget.forced ? null : AppBar(title: const Text('Đổi mật khẩu')), body: Center(child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 480), child: Card(margin: const EdgeInsets.all(24), child: Padding(padding: const EdgeInsets.all(24), child: Column(mainAxisSize: MainAxisSize.min, children: [
      Text(widget.forced ? 'Đổi mật khẩu lần đầu (bắt buộc)' : 'Đổi mật khẩu', style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
      const SizedBox(height: 16),
      TextField(controller: oldC, obscureText: true, decoration: const InputDecoration(labelText: 'Mật khẩu cũ', border: OutlineInputBorder())),
      const SizedBox(height: 10),
      TextField(controller: newC, obscureText: true, decoration: const InputDecoration(labelText: 'Mật khẩu mới', border: OutlineInputBorder())),
      const SizedBox(height: 10),
      TextField(controller: new2C, obscureText: true, decoration: const InputDecoration(labelText: 'Nhập lại mật khẩu mới', border: OutlineInputBorder())),
      if (msg != null) Padding(padding: const EdgeInsets.only(top: 8), child: Text(msg!, style: TextStyle(color: err ? Colors.red : Colors.green))),
      const SizedBox(height: 14),
      FilledButton(onPressed: () async {
        if (newC.text != new2C.text) { setState(() { msg='Mật khẩu nhập lại không khớp'; err=true; }); return; }
        try {
          final uid = widget.appState.currentUser!['id'] as int;
          await widget.appState.repo.changePassword(uid, oldC.text, newC.text);
          final refreshed = await widget.appState.repo.query('SELECT u.*, r.code as role_code, r.name as role_name FROM users u JOIN roles r ON r.id=u.role_id WHERE u.id=?', [uid]);
          widget.appState.setUser(refreshed.first);
          if (!context.mounted) return;
          if (widget.forced) {
            Navigator.of(context).pushReplacement(MaterialPageRoute(builder: (_) => HomeShell(appState: widget.appState)));
          } else { setState(() { msg='Đổi mật khẩu thành công'; err=false; }); }
        } catch (e) {
          if (!mounted) return;
          setState(() { msg=e.toString(); err=true; });
        }
      }, child: const Text('Đổi mật khẩu'))
    ]))))));
  }
}
