import 'package:flutter/material.dart';
import '../../core/app_state.dart';

class DashboardScreen extends StatefulWidget { final AppState appState; const DashboardScreen({super.key, required this.appState}); @override State<DashboardScreen> createState() => _DashboardScreenState(); }
class _DashboardScreenState extends State<DashboardScreen> {
  Map<String,int>? counts;
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { final c = await widget.appState.repo.dashboardCounts(); if(mounted) setState(()=>counts=c); }
  @override Widget build(BuildContext context){
    final c = counts; if(c==null) return const Center(child:CircularProgressIndicator());
    final items = [
      ('Nhân viên', c['employees']), ('Phòng ban', c['departments']), ('Thiết bị', c['equipment']), ('Kho', c['warehouses']),
      ('Cấp phát đang giữ', c['assignments_active']), ('Bảo trì đang mở', c['maintenance_open']), ('Điều chuyển', c['transfers']), ('Thanh lý', c['disposals']),
    ];
    return RefreshIndicator(onRefresh: _load, child: ListView(padding: const EdgeInsets.all(16), children:[
      const Text('Tổng quan', style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold)),
      const SizedBox(height: 12),
      Wrap(spacing: 12, runSpacing: 12, children: items.map((e)=>SizedBox(width: 220, child: Card(child: Padding(padding: const EdgeInsets.all(16), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children:[Text(e.$1), const SizedBox(height:8), Text('${e.$2}', style: const TextStyle(fontSize: 30, fontWeight: FontWeight.bold, color: Color(0xFF123A63)))]))))).toList()),
      const SizedBox(height: 16),
      const Card(child: Padding(padding: EdgeInsets.all(16), child: Text('HEM Android offline (Flutter + SQLite). Dữ liệu lưu trong bộ nhớ ứng dụng. D-001..D-010 vẫn OPEN/NEED_USER_CONFIRMATION (MVP giả định an toàn).'))),
    ]));
  }
}

class SimpleTableScreen extends StatefulWidget {
  final AppState appState; final String title; final Future<List<Map<String,Object?>>> Function() loader;
  final List<String> columns; final List<String> keys; final Widget Function(VoidCallback reload)? formBuilder;
  const SimpleTableScreen({super.key, required this.appState, required this.title, required this.loader, required this.columns, required this.keys, this.formBuilder});
  @override State<SimpleTableScreen> createState() => _SimpleTableScreenState();
}
class _SimpleTableScreenState extends State<SimpleTableScreen> {
  List<Map<String,Object?>> rows = []; bool loading=true; String? err;
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { setState(()=>loading=true); try{ rows = await widget.loader(); err=null; } catch(e){ err=e.toString(); } if(mounted) setState(()=>loading=false); }
  @override Widget build(BuildContext context){
    return ListView(padding: const EdgeInsets.all(16), children:[
      Text(widget.title, style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold)),
      const SizedBox(height: 12),
      if(widget.formBuilder!=null) Card(child: Padding(padding: const EdgeInsets.all(12), child: widget.formBuilder!(_load))),
      const SizedBox(height: 12),
      if(loading) const Center(child:CircularProgressIndicator()) else if(err!=null) Text(err!, style: const TextStyle(color: Colors.red))
      else Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: widget.columns.map((c)=>DataColumn(label: Text(c))).toList(), rows: rows.map((r)=>DataRow(cells: widget.keys.map((k)=>DataCell(Text('${r[k] ?? ''}'))).toList())).toList()))),
    ]);
  }
}

InputDecoration _dec(String label)=>InputDecoration(labelText: label, border: const OutlineInputBorder(), isDense: true);
void _snack(BuildContext c, String m, {bool err=false})=>ScaffoldMessenger.of(c).showSnackBar(SnackBar(content: Text(m), backgroundColor: err?Colors.red:null));

class EmployeesScreen extends StatelessWidget { final AppState appState; const EmployeesScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){
    final code=TextEditingController(); final name=TextEditingController(); final phone=TextEditingController();
    return SimpleTableScreen(appState: appState, title:'Nhân viên', loader: ()=>appState.repo.query('SELECT e.id,e.code,e.full_name,e.phone,d.name as department_name,e.status FROM employees e LEFT JOIN departments d ON d.id=e.department_id ORDER BY e.id DESC'),
      columns: const ['ID','Mã','Họ tên','SĐT','Phòng ban','Trạng thái'], keys: const ['id','code','full_name','phone','department_name','status'],
      formBuilder: (reload)=>Wrap(spacing:8, runSpacing:8, crossAxisAlignment: WrapCrossAlignment.center, children:[
        SizedBox(width:160, child: TextField(controller: code, decoration:_dec('Mã NV'))),
        SizedBox(width:260, child: TextField(controller: name, decoration:_dec('Họ tên'))),
        SizedBox(width:180, child: TextField(controller: phone, decoration:_dec('SĐT'))),
        FilledButton(onPressed: () async {
          try {
            await appState.repo.insert('employees', {'code':code.text.trim(),'full_name':name.text.trim(),'phone':phone.text.trim(),'status':'ACTIVE','is_active':1,'created_at':DateTime.now().toUtc().toIso8601String(),'updated_at':DateTime.now().toUtc().toIso8601String()}, actorId: appState.currentUser?['id'] as int?, auditEntity:'employees');
            code.clear(); name.clear(); phone.clear(); reload();
            if (!context.mounted) return;
            _snack(context,'Đã lưu');
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Thêm'))
      ]));
  }
}

class DepartmentsScreen extends StatelessWidget { final AppState appState; const DepartmentsScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){ final code=TextEditingController(); final name=TextEditingController();
    return SimpleTableScreen(appState: appState, title:'Phòng ban', loader: ()=>appState.repo.list('departments'), columns: const ['ID','Mã','Tên'], keys: const ['id','code','name'],
      formBuilder: (reload)=>Wrap(spacing:8,runSpacing:8,children:[SizedBox(width:160,child:TextField(controller:code,decoration:_dec('Mã'))), SizedBox(width:260,child:TextField(controller:name,decoration:_dec('Tên phòng ban'))), FilledButton(onPressed:() async {
          try {
            await appState.repo.insert('departments', {'code':code.text.trim(),'name':name.text.trim(),'is_active':1,'created_at':DateTime.now().toUtc().toIso8601String()}, actorId: appState.currentUser?['id'] as int?, auditEntity:'departments');
            code.clear(); name.clear(); reload();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Thêm'))])); }
}

class EquipmentScreen extends StatelessWidget { final AppState appState; const EquipmentScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){ final code=TextEditingController(); final name=TextEditingController(); final unit=TextEditingController(text:'cái');
    return SimpleTableScreen(appState: appState, title:'Thiết bị', loader: ()=>appState.repo.query('SELECT e.id,e.code,e.name,e.unit,c.name as category_name,e.status FROM equipment e LEFT JOIN equipment_categories c ON c.id=e.category_id ORDER BY e.id DESC'),
      columns: const ['ID','Mã','Tên','ĐVT','Danh mục','Trạng thái'], keys: const ['id','code','name','unit','category_name','status'],
      formBuilder: (reload)=>Wrap(spacing:8,runSpacing:8,children:[SizedBox(width:140,child:TextField(controller:code,decoration:_dec('Mã'))), SizedBox(width:260,child:TextField(controller:name,decoration:_dec('Tên thiết bị'))), SizedBox(width:100,child:TextField(controller:unit,decoration:_dec('ĐVT'))), FilledButton(onPressed:() async {
          try {
            await appState.repo.insert('equipment', {'code':code.text.trim(),'name':name.text.trim(),'unit':unit.text.trim(),'status':'IN_STOCK','created_at':DateTime.now().toUtc().toIso8601String(),'updated_at':DateTime.now().toUtc().toIso8601String()}, actorId: appState.currentUser?['id'] as int?, auditEntity:'equipment');
            code.clear(); name.clear(); reload();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Thêm'))])); }
}

class StockScreen extends StatefulWidget { final AppState appState; const StockScreen({super.key, required this.appState}); @override State<StockScreen> createState()=>_StockScreenState(); }
class _StockScreenState extends State<StockScreen>{
  List<Map<String,Object?>> balances=[]; List<Map<String,Object?>> moves=[]; List<Map<String,Object?>> eqs=[]; List<Map<String,Object?>> whs=[];
  int? eqId; int? whId; final qty=TextEditingController(); final note=TextEditingController();
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { balances=await widget.appState.repo.balances(); moves=await widget.appState.repo.movements(); eqs=await widget.appState.repo.list('equipment'); whs=await widget.appState.repo.list('warehouses'); if(mounted) setState((){}); }
  @override Widget build(BuildContext context){
    return ListView(padding: const EdgeInsets.all(16), children:[
      const Text('Nhập / Xuất / Tồn kho', style: TextStyle(fontSize:22,fontWeight:FontWeight.bold)), const SizedBox(height:12),
      Card(child: Padding(padding: const EdgeInsets.all(12), child: Wrap(spacing:8, runSpacing:8, crossAxisAlignment: WrapCrossAlignment.center, children:[
        DropdownButton<int>(hint: const Text('Thiết bị'), value: eqId, items: eqs.map((e)=>DropdownMenuItem(value:e['id'] as int, child: Text('${e['code']} - ${e['name']}'))).toList(), onChanged:(v)=>setState(()=>eqId=v)),
        DropdownButton<int>(hint: const Text('Kho'), value: whId, items: whs.map((w)=>DropdownMenuItem(value:w['id'] as int, child: Text('${w['name']}'))).toList(), onChanged:(v)=>setState(()=>whId=v)),
        SizedBox(width:100, child: TextField(controller: qty, decoration:_dec('SL'), keyboardType: TextInputType.number)),
        SizedBox(width:180, child: TextField(controller: note, decoration:_dec('Ghi chú'))),
        FilledButton(onPressed: () async {
          try {
            await widget.appState.repo.stockIn(equipmentId:eqId!, warehouseId:whId!, qty:int.parse(qty.text), note:note.text, actorId: widget.appState.currentUser?['id'] as int?);
            qty.clear(); note.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Nhập kho')),
        OutlinedButton(onPressed: () async {
          try {
            await widget.appState.repo.stockOut(equipmentId:eqId!, warehouseId:whId!, qty:int.parse(qty.text), note:note.text, actorId: widget.appState.currentUser?['id'] as int?);
            qty.clear(); note.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Xuất kho')),
      ]))),
      const SizedBox(height:12),
      const Text('Tồn kho', style: TextStyle(fontWeight: FontWeight.bold)),
      Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: const [DataColumn(label:Text('Kho')),DataColumn(label:Text('Mã TB')),DataColumn(label:Text('Tên TB')),DataColumn(label:Text('SL'))], rows: balances.map((r)=>DataRow(cells:[DataCell(Text('${r['warehouse_name']}')),DataCell(Text('${r['equipment_code']}')),DataCell(Text('${r['equipment_name']}')),DataCell(Text('${r['quantity']}'))])).toList()))),
      const SizedBox(height:12),
      const Text('Giao dịch gần đây', style: TextStyle(fontWeight: FontWeight.bold)),
      Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: const [DataColumn(label:Text('TG')),DataColumn(label:Text('Loại')),DataColumn(label:Text('Thiết bị')),DataColumn(label:Text('Kho')),DataColumn(label:Text('SL'))], rows: moves.map((r)=>DataRow(cells:[DataCell(Text('${r['created_at']}')),DataCell(Text('${r['movement_type']}')),DataCell(Text('${r['equipment_name']}')),DataCell(Text('${r['warehouse_name']??''}')),DataCell(Text('${r['quantity']}'))])).toList()))),
    ]);
  }
}

class AssignmentsScreen extends StatefulWidget { final AppState appState; const AssignmentsScreen({super.key, required this.appState}); @override State<AssignmentsScreen> createState()=>_AssignmentsScreenState(); }
class _AssignmentsScreenState extends State<AssignmentsScreen>{
  List<Map<String,Object?>> rows=[]; List<Map<String,Object?>> emps=[]; List<Map<String,Object?>> eqs=[]; List<Map<String,Object?>> whs=[];
  int? empId; int? eqId; int? whId; final code=TextEditingController(); final qty=TextEditingController(); final date=TextEditingController(text: DateTime.now().toIso8601String().substring(0,10));
  final retId=TextEditingController(); final retQty=TextEditingController(); final retDate=TextEditingController(text: DateTime.now().toIso8601String().substring(0,10));
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { rows=await widget.appState.repo.assignments(); emps=await widget.appState.repo.list('employees'); eqs=await widget.appState.repo.list('equipment'); whs=await widget.appState.repo.list('warehouses'); if(mounted) setState((){}); }
  @override Widget build(BuildContext context){
    return ListView(padding: const EdgeInsets.all(16), children:[
      const Text('Cấp phát / Thu hồi', style: TextStyle(fontSize:22,fontWeight:FontWeight.bold)), const SizedBox(height:12),
      Card(child: Padding(padding: const EdgeInsets.all(12), child: Wrap(spacing:8, runSpacing:8, children:[
        SizedBox(width:120, child:TextField(controller:code, decoration:_dec('Mã phiếu'))),
        DropdownButton<int>(hint: const Text('Nhân viên'), value: empId, items: emps.map((e)=>DropdownMenuItem(value:e['id'] as int, child: Text('${e['full_name']}'))).toList(), onChanged:(v)=>setState(()=>empId=v)),
        DropdownButton<int>(hint: const Text('Thiết bị'), value: eqId, items: eqs.map((e)=>DropdownMenuItem(value:e['id'] as int, child: Text('${e['name']}'))).toList(), onChanged:(v)=>setState(()=>eqId=v)),
        DropdownButton<int>(hint: const Text('Kho'), value: whId, items: whs.map((w)=>DropdownMenuItem(value:w['id'] as int, child: Text('${w['name']}'))).toList(), onChanged:(v)=>setState(()=>whId=v)),
        SizedBox(width:80, child:TextField(controller:qty, decoration:_dec('SL'))), SizedBox(width:140, child:TextField(controller:date, decoration:_dec('Ngày'))),
        FilledButton(onPressed: () async {
          try {
            await widget.appState.repo.createAssignment(code:code.text, employeeId:empId!, equipmentId:eqId!, warehouseId:whId!, qty:int.parse(qty.text), assignedDate:date.text, actorId: widget.appState.currentUser?['id'] as int?);
            code.clear(); qty.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Cấp phát')),
      ]))),
      Card(child: Padding(padding: const EdgeInsets.all(12), child: Wrap(spacing:8, runSpacing:8, children:[
        SizedBox(width:120, child:TextField(controller:retId, decoration:_dec('ID phiếu'))),
        SizedBox(width:100, child:TextField(controller:retQty, decoration:_dec('SL trả'))),
        SizedBox(width:140, child:TextField(controller:retDate, decoration:_dec('Ngày trả'))),
        OutlinedButton(onPressed: () async {
          try {
            await widget.appState.repo.returnAssignment(assignmentId:int.parse(retId.text), qty:int.parse(retQty.text), returnDate:retDate.text, actorId: widget.appState.currentUser?['id'] as int?);
            retId.clear(); retQty.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Thu hồi')),
      ]))),
      Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: const [DataColumn(label:Text('ID')),DataColumn(label:Text('Mã')),DataColumn(label:Text('Nhân viên')),DataColumn(label:Text('Thiết bị')),DataColumn(label:Text('SL')),DataColumn(label:Text('Đã trả')),DataColumn(label:Text('TT'))], rows: rows.map((r)=>DataRow(cells:[DataCell(Text('${r['id']}')),DataCell(Text('${r['code']}')),DataCell(Text('${r['employee_name']}')),DataCell(Text('${r['equipment_name']}')),DataCell(Text('${r['quantity']}')),DataCell(Text('${r['returned_qty']}')),DataCell(Text('${r['status']}'))])).toList()))),
    ]);
  }
}

class TransfersScreen extends StatefulWidget { final AppState appState; const TransfersScreen({super.key, required this.appState}); @override State<TransfersScreen> createState()=>_TransfersScreenState(); }
class _TransfersScreenState extends State<TransfersScreen>{
  List<Map<String,Object?>> rows=[]; List<Map<String,Object?>> eqs=[]; List<Map<String,Object?>> whs=[];
  int? eqId; int? fromId; int? toId; final code=TextEditingController(); final qty=TextEditingController(); final date=TextEditingController(text: DateTime.now().toIso8601String().substring(0,10));
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { rows=await widget.appState.repo.transfers(); eqs=await widget.appState.repo.list('equipment'); whs=await widget.appState.repo.list('warehouses'); if(mounted) setState((){}); }
  @override Widget build(BuildContext context){
    return ListView(padding: const EdgeInsets.all(16), children:[
      const Text('Điều chuyển thiết bị', style: TextStyle(fontSize:22,fontWeight:FontWeight.bold)), const SizedBox(height:12),
      Card(child: Padding(padding: const EdgeInsets.all(12), child: Wrap(spacing:8, runSpacing:8, children:[
        SizedBox(width:120, child:TextField(controller:code, decoration:_dec('Mã phiếu'))),
        DropdownButton<int>(hint: const Text('Thiết bị'), value: eqId, items: eqs.map((e)=>DropdownMenuItem(value:e['id'] as int, child: Text('${e['name']}'))).toList(), onChanged:(v)=>setState(()=>eqId=v)),
        DropdownButton<int>(hint: const Text('Từ kho'), value: fromId, items: whs.map((w)=>DropdownMenuItem(value:w['id'] as int, child: Text('${w['name']}'))).toList(), onChanged:(v)=>setState(()=>fromId=v)),
        DropdownButton<int>(hint: const Text('Đến kho'), value: toId, items: whs.map((w)=>DropdownMenuItem(value:w['id'] as int, child: Text('${w['name']}'))).toList(), onChanged:(v)=>setState(()=>toId=v)),
        SizedBox(width:80, child:TextField(controller:qty, decoration:_dec('SL'))), SizedBox(width:140, child:TextField(controller:date, decoration:_dec('Ngày'))),
        FilledButton(onPressed: () async {
          try {
            await widget.appState.repo.createTransfer(code:code.text, equipmentId:eqId!, fromWh:fromId!, toWh:toId!, qty:int.parse(qty.text), date:date.text, actorId: widget.appState.currentUser?['id'] as int?);
            code.clear(); qty.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Điều chuyển')),
      ]))),
      Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: const [DataColumn(label:Text('ID')),DataColumn(label:Text('Mã')),DataColumn(label:Text('Thiết bị')),DataColumn(label:Text('Từ')),DataColumn(label:Text('Đến')),DataColumn(label:Text('SL')),DataColumn(label:Text('Ngày'))], rows: rows.map((r)=>DataRow(cells:[DataCell(Text('${r['id']}')),DataCell(Text('${r['code']}')),DataCell(Text('${r['equipment_name']}')),DataCell(Text('${r['from_name']}')),DataCell(Text('${r['to_name']}')),DataCell(Text('${r['quantity']}')),DataCell(Text('${r['transfer_date']}'))])).toList()))),
    ]);
  }
}

class MaintenanceScreen extends StatelessWidget { final AppState appState; const MaintenanceScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){ final code=TextEditingController(); final eqId=TextEditingController(); final date=TextEditingController(text: DateTime.now().toIso8601String().substring(0,10)); final desc=TextEditingController();
    return SimpleTableScreen(appState: appState, title:'Bảo trì / Sửa chữa', loader: ()=>appState.repo.query('SELECT m.id,m.code,e.name as equipment_name,m.maintenance_type,m.status,m.requested_date FROM maintenance_records m JOIN equipment e ON e.id=m.equipment_id ORDER BY m.id DESC'),
      columns: const ['ID','Mã','Thiết bị','Loại','TT','Ngày'], keys: const ['id','code','equipment_name','maintenance_type','status','requested_date'],
      formBuilder: (reload)=>Wrap(spacing:8,runSpacing:8,children:[SizedBox(width:120,child:TextField(controller:code,decoration:_dec('Mã'))), SizedBox(width:100,child:TextField(controller:eqId,decoration:_dec('ID TB'))), SizedBox(width:140,child:TextField(controller:date,decoration:_dec('Ngày YC'))), SizedBox(width:220,child:TextField(controller:desc,decoration:_dec('Mô tả'))), FilledButton(onPressed:() async {
          try {
            await appState.repo.insert('maintenance_records', {'code':code.text.trim(),'equipment_id':int.parse(eqId.text),'maintenance_type':'MAINTENANCE','description':desc.text,'status':'OPEN','requested_date':date.text,'created_at':DateTime.now().toUtc().toIso8601String()}, actorId: appState.currentUser?['id'] as int?, auditEntity:'maintenance_records');
            code.clear(); desc.clear(); reload();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Tạo phiếu'))])); }
}

class DisposalsScreen extends StatefulWidget { final AppState appState; const DisposalsScreen({super.key, required this.appState}); @override State<DisposalsScreen> createState()=>_DisposalsScreenState(); }
class _DisposalsScreenState extends State<DisposalsScreen>{
  List<Map<String,Object?>> rows=[]; List<Map<String,Object?>> eqs=[]; List<Map<String,Object?>> whs=[];
  int? eqId; int? whId; final code=TextEditingController(); final qty=TextEditingController(); final date=TextEditingController(text: DateTime.now().toIso8601String().substring(0,10)); final reason=TextEditingController();
  @override void initState(){ super.initState(); _load(); }
  Future<void> _load() async { rows=await widget.appState.repo.disposals(); eqs=await widget.appState.repo.list('equipment'); whs=await widget.appState.repo.list('warehouses'); if(mounted) setState((){}); }
  @override Widget build(BuildContext context){
    return ListView(padding: const EdgeInsets.all(16), children:[
      const Text('Thanh lý thiết bị', style: TextStyle(fontSize:22,fontWeight:FontWeight.bold)), const SizedBox(height:12),
      Card(child: Padding(padding: const EdgeInsets.all(12), child: Wrap(spacing:8, runSpacing:8, children:[
        SizedBox(width:120, child:TextField(controller:code, decoration:_dec('Mã phiếu'))),
        DropdownButton<int>(hint: const Text('Thiết bị'), value: eqId, items: eqs.map((e)=>DropdownMenuItem(value:e['id'] as int, child: Text('${e['name']}'))).toList(), onChanged:(v)=>setState(()=>eqId=v)),
        DropdownButton<int>(hint: const Text('Kho (trừ tồn)'), value: whId, items: [const DropdownMenuItem<int>(value:null, child: Text('Không trừ kho')), ...whs.map((w)=>DropdownMenuItem(value:w['id'] as int, child: Text('${w['name']}')))], onChanged:(v)=>setState(()=>whId=v)),
        SizedBox(width:80, child:TextField(controller:qty, decoration:_dec('SL'))), SizedBox(width:140, child:TextField(controller:date, decoration:_dec('Ngày'))), SizedBox(width:200, child:TextField(controller:reason, decoration:_dec('Lý do'))),
        FilledButton(onPressed: () async {
          try {
            await widget.appState.repo.createDisposal(code:code.text, equipmentId:eqId!, warehouseId:whId, qty:int.parse(qty.text), date:date.text, reason:reason.text, actorId: widget.appState.currentUser?['id'] as int?);
            code.clear(); qty.clear(); reason.clear(); await _load();
          } catch(e) {
            if (!context.mounted) return;
            _snack(context,'$e',err:true);
          }
        }, child: const Text('Lưu thanh lý')),
      ]))),
      Card(child: SingleChildScrollView(scrollDirection: Axis.horizontal, child: DataTable(columns: const [DataColumn(label:Text('ID')),DataColumn(label:Text('Mã')),DataColumn(label:Text('Thiết bị')),DataColumn(label:Text('Kho')),DataColumn(label:Text('SL')),DataColumn(label:Text('Ngày')),DataColumn(label:Text('Lý do'))], rows: rows.map((r)=>DataRow(cells:[DataCell(Text('${r['id']}')),DataCell(Text('${r['code']}')),DataCell(Text('${r['equipment_name']}')),DataCell(Text('${r['warehouse_name']??''}')),DataCell(Text('${r['quantity']}')),DataCell(Text('${r['disposal_date']}')),DataCell(Text('${r['reason']??''}'))])).toList()))),
    ]);
  }
}

class ReportsScreen extends StatelessWidget { final AppState appState; const ReportsScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){ return FutureBuilder<Map<String,int>>(future: appState.repo.dashboardCounts(), builder:(context,s){ if(!s.hasData) return const Center(child:CircularProgressIndicator()); final c=s.data!; return ListView(padding: const EdgeInsets.all(16), children:[const Text('Báo cáo / Thống kê', style: TextStyle(fontSize:22,fontWeight:FontWeight.bold)), const SizedBox(height:12), ...c.entries.map((e)=>ListTile(title: Text(e.key), trailing: Text('${e.value}', style: const TextStyle(fontWeight: FontWeight.bold)))), const Divider(), const Text('Lưu ý: bản APK này là wrapper WebView native trỏ tới server local HEM (127.0.0.1:8088). Để dùng offline độc lập hoàn toàn cần build Flutter native từ CI x86_64 (xem báo cáo).')]);}); }
}

class AuditScreen extends StatelessWidget { final AppState appState; const AuditScreen({super.key, required this.appState});
  @override Widget build(BuildContext context){ return SimpleTableScreen(appState: appState, title:'Nhật ký thao tác', loader: ()=>appState.repo.query('SELECT a.id,a.created_at,u.username,a.action,a.entity,a.entity_id,a.detail FROM audit_logs a LEFT JOIN users u ON u.id=a.user_id ORDER BY a.id DESC LIMIT 200'), columns: const ['ID','TG','User','Hành động','Đối tượng','ID đối tượng','Chi tiết'], keys: const ['id','created_at','username','action','entity','entity_id','detail']); }
}
