from __future__ import annotations
import html
import json
import os
import sqlite3
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse
from pathlib import Path

from ..core.config import APP_NAME, APP_VERSION, db_path
from ..core.security import hash_password
from ..db.connection import get_conn, init_db
from ..db.seed import seed_defaults
from ..db.repo import Repo
from ..services.auth import AuthService, AuthError

SESSION_COOKIE = "HEM_SESSION"

# Simple in-memory session store (single-user local app).
SESSIONS: dict[str, dict] = {}


def esc(v):
    if v is None: return ""
    return html.escape(str(v))


def layout(title: str, body: str, user=None, msg: str = "", err: str = ""):
    nav = ""
    if user:
        nav = f"""
        <nav class='nav'>
          <a href='/'>Tổng quan</a>
          <a href='/employees'>Nhân viên</a>
          <a href='/departments'>Phòng ban</a>
          <a href='/equipment'>Thiết bị</a>
          <a href='/warehouses'>Kho</a>
          <a href='/stock'>Nhập/Xuất/Tồn</a>
          <a href='/assignments'>Cấp phát</a>
          <a href='/maintenance'>Bảo trì</a>
          <a href='/transfers'>Điều chuyển</a>
          <a href='/disposals'>Thanh lý</a>
          <a href='/reports'>Báo cáo</a>
          <a href='/backup'>Sao lưu</a>
          <a href='/audit'>Nhật ký</a>
          <span class='spacer'></span>
          <span class='user'>{esc(user['full_name'])} ({esc(user['role_code'])})</span>
          <a href='/change-password'>Đổi mật khẩu</a>
          <a href='/logout'>Đăng xuất</a>
        </nav>"""
    flash = ""
    if msg: flash += f"<div class='msg ok'>{esc(msg)}</div>"
    if err: flash += f"<div class='msg err'>{esc(err)}</div>"
    return f"""<!doctype html><html lang='vi'><head>
<meta charset='utf-8'/><meta name='viewport' content='width=device-width,initial-scale=1'/>
<title>{esc(title)} - HEM</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#f5f7fb;color:#1a2230}}
header{{background:#123a63;color:#fff;padding:12px 16px}} header h1{{margin:0;font-size:20px}} header small{{opacity:.85}}
.nav{{display:flex;flex-wrap:wrap;gap:8px;padding:10px 16px;background:#e9eef6;border-bottom:1px solid #d5deea}}
.nav a{{text-decoration:none;color:#123a63;padding:6px 10px;border-radius:6px;background:#fff;border:1px solid #d5deea}}
.nav .spacer{{flex:1}} .nav .user{{padding:6px 8px;color:#334}}
main{{padding:16px;max-width:1200px;margin:0 auto}}
.card{{background:#fff;border:1px solid #dbe3ef;border-radius:10px;padding:14px;margin-bottom:14px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}}
.stat{{background:#fff;border:1px solid #dbe3ef;border-radius:10px;padding:14px}} .stat .n{{font-size:28px;font-weight:700;color:#123a63}}
table{{width:100%;border-collapse:collapse;background:#fff}} th,td{{padding:8px;border-bottom:1px solid #e6ebf2;text-align:left;font-size:14px;vertical-align:top}} th{{background:#f2f6fb}}
input,select,textarea{{padding:8px;border:1px solid #cfd8e6;border-radius:6px;width:100%;box-sizing:border-box}} label{{display:block;margin:8px 0 4px;font-size:14px}}
button,.btn{{background:#123a63;color:#fff;border:none;padding:9px 14px;border-radius:7px;cursor:pointer;text-decoration:none;display:inline-block}}
.row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}}
.msg{{padding:10px 12px;border-radius:8px;margin:10px 0}} .ok{{background:#e8f7ee;border:1px solid #bde5ca}} .err{{background:#fdecec;border:1px solid #f2caca}}
.muted{{color:#667}} form.inline{{display:inline}}
</style></head><body>
<header><h1>{esc(APP_NAME)}</h1><small>Phiên bản {esc(APP_VERSION)} — Dữ liệu cục bộ SQLite (offline-first)</small></header>
{nav}
<main>{flash}{body}</main>
</body></html>"""


def render_login(err=""):
    body = f"""
    <div class='card' style='max-width:420px;margin:40px auto'>
      <h2>Đăng nhập</h2>
      <form method='post' action='/login'>
        <label>Tên đăng nhập</label><input name='username' required autofocus />
        <label>Mật khẩu</label><input name='password' type='password' required />
        <p><button type='submit'>Đăng nhập</button></p>
      </form>
      <p class='muted'>Tài khoản mặc định: admin / Admin@123 (nên đổi sau khi vào hệ thống).</p>
    </div>"""
    return layout("Đăng nhập", body, None, err=err)


class App:
    def __init__(self, db_file=None):
        self.db_file = str(db_file or db_path())

    def connect(self):
        conn = get_conn(self.db_file)
        init_db(conn)
        seed_defaults(conn)
        return conn


app_state = App()


class Handler(BaseHTTPRequestHandler):
    server_version = "HEMHTTP/0.1"

    def _parse(self):
        u = urlparse(self.path)
        return u.path, parse_qs(u.query)

    def _read_form(self):
        length = int(self.headers.get('Content-Length', '0') or '0')
        raw = self.rfile.read(length) if length else b''
        return parse_qs(raw.decode('utf-8', errors='replace'))

    def _cookies(self):
        c = {}
        raw = self.headers.get('Cookie', '')
        for part in raw.split(';'):
            if '=' in part:
                k,v = part.strip().split('=',1)
                c[k]=v
        return c

    def _user(self):
        sid = self._cookies().get(SESSION_COOKIE)
        if not sid: return None
        return SESSIONS.get(sid)

    def _send(self, content: str, status=200, headers=None):
        b = content.encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(b)))
        for k,v in (headers or []): self.send_header(k,v)
        self.end_headers()
        self.wfile.write(b)

    def _redirect(self, to, headers=None):
        self.send_response(302)
        self.send_header('Location', to)
        for k,v in (headers or []): self.send_header(k,v)
        self.end_headers()

    def _need_login(self):
        if not self._user():
            self._redirect('/login')
            return True
        return False

    def do_GET(self):
        path, qs = self._parse()
        try:
            if path == '/login':
                return self._send(render_login())
            if path == '/logout':
                sid = self._cookies().get(SESSION_COOKIE)
                if sid and sid in SESSIONS: del SESSIONS[sid]
                return self._redirect('/login', [('Set-Cookie', f'{SESSION_COOKIE}=; Path=/; Max-Age=0; HttpOnly')])
            if path == '/change-password':
                if self._need_login(): return
                user = self._user()
                body = """<h2>Đổi mật khẩu</h2><div class='card' style='max-width:520px'><form method='post' action='/change-password'>
                <label>Mật khẩu cũ</label><input type='password' name='old_password' required>
                <label>Mật khẩu mới</label><input type='password' name='new_password' required>
                <label>Nhập lại mật khẩu mới</label><input type='password' name='new_password2' required>
                <p><button>Đổi mật khẩu</button></p></form></div>"""
                return self._send(layout('Đổi mật khẩu', body, user))
            if self._need_login(): return
            user = self._user()
            conn = app_state.connect()
            repo = Repo(conn)
            try:
                if path == '/':
                    c = repo.dashboard_counts()
                    body = f"""<h2>Tổng quan</h2>
<div class='grid'>
  <div class='stat'><div class='muted'>Nhân viên</div><div class='n'>{c['employees']}</div></div>
  <div class='stat'><div class='muted'>Phòng ban</div><div class='n'>{c['departments']}</div></div>
  <div class='stat'><div class='muted'>Thiết bị</div><div class='n'>{c['equipment']}</div></div>
  <div class='stat'><div class='muted'>Kho</div><div class='n'>{c['warehouses']}</div></div>
  <div class='stat'><div class='muted'>Cấp phát đang giữ</div><div class='n'>{c['assignments_active']}</div></div>
  <div class='stat'><div class='muted'>Bảo trì đang mở</div><div class='n'>{c['maintenance_open']}</div></div>
</div>
<div class='card'><h3>Trạng thái triển khai</h3>
<p>Ứng dụng HEM đang chạy ở chế độ offline-first với SQLite cục bộ. Các module cơ bản đã có CRUD/ghi nhận nghiệp vụ và audit log. D-001..D-010 vẫn OPEN (xem docs/AUDIT/05_DECISION_REGISTER_REVIEW.md).</p>
</div>"""
                    return self._send(layout('Tổng quan', body, user))
                if path == '/departments':
                    rows = repo.list_departments()
                    body = "<h2>Phòng ban</h2><div class='card'><h3>Thêm phòng ban</h3><form method='post' action='/departments/create'><div class='row'><div><label>Mã</label><input name='code' required></div><div><label>Tên phòng ban</label><input name='name' required></div></div><p><button>Lưu</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Tên</th><th>Cha</th></tr>" + ''.join(f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['name'])}</td><td>{esc(r.get('parent_name'))}</td></tr>" for r in rows) + "</table></div>"
                    return self._send(layout('Phòng ban', body, user))
                if path == '/employees':
                    q = (qs.get('q') or [''])[0]
                    rows = repo.list_employees(q)
                    depts = repo.list_departments(); poss = repo.list_positions()
                    body = f"<h2>Nhân viên</h2><div class='card'><form method='get' action='/employees'><div class='row'><div><label>Tìm kiếm</label><input name='q' value='{esc(q)}' placeholder='Mã hoặc họ tên'></div><div style='align-self:end'><button>Tìm</button></div></div></form></div>"
                    body += "<div class='card'><h3>Thêm nhân viên</h3><form method='post' action='/employees/create'><div class='row'>"
                    body += "<div><label>Mã NV</label><input name='code' required></div><div><label>Họ tên</label><input name='full_name' required></div>"
                    body += "<div><label>Điện thoại</label><input name='phone'></div><div><label>Email</label><input name='email'></div>"
                    body += "<div><label>Phòng ban</label><select name='department_id'><option value=''>--Chọn--</option>" + ''.join(f"<option value='{d['id']}'>{esc(d['name'])}</option>" for d in depts) + "</select></div>"
                    body += "<div><label>Chức vụ</label><select name='position_id'><option value=''>--Chọn--</option>" + ''.join(f"<option value='{p['id']}'>{esc(p['name'])}</option>" for p in poss) + "</select></div>"
                    body += "</div><p><button>Lưu nhân viên</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Họ tên</th><th>Phòng ban</th><th>Chức vụ</th><th>Trạng thái</th></tr>"
                    for r in rows:
                        body += f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['full_name'])}</td><td>{esc(r.get('department_name'))}</td><td>{esc(r.get('position_name'))}</td><td>{esc(r['status'])}</td></tr>"
                    body += "</table></div>"
                    return self._send(layout('Nhân viên', body, user))
                if path == '/equipment':
                    rows = repo.list_equipment((qs.get('q') or [''])[0])
                    cats = repo.list_categories()
                    body = "<h2>Thiết bị</h2><div class='card'><h3>Thêm danh mục</h3><form method='post' action='/categories/create'><div class='row'><div><label>Mã</label><input name='code' required></div><div><label>Tên</label><input name='name' required></div><div style='align-self:end'><button>Lưu danh mục</button></div></div></form></div>"
                    body += "<div class='card'><h3>Thêm thiết bị</h3><form method='post' action='/equipment/create'><div class='row'>"
                    body += "<div><label>Mã</label><input name='code' required></div><div><label>Tên thiết bị</label><input name='name' required></div>"
                    body += "<div><label>Danh mục</label><select name='category_id'><option value=''>--</option>" + ''.join(f"<option value='{c['id']}'>{esc(c['name'])}</option>" for c in cats) + "</select></div>"
                    body += "<div><label>Đơn vị</label><input name='unit' value='cái'></div></div><p><button>Lưu thiết bị</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Tên</th><th>Danh mục</th><th>ĐVT</th><th>Trạng thái</th></tr>"
                    for r in rows: body += f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['name'])}</td><td>{esc(r.get('category_name'))}</td><td>{esc(r['unit'])}</td><td>{esc(r['status'])}</td></tr>"
                    body += "</table></div>"
                    return self._send(layout('Thiết bị', body, user))
                if path == '/warehouses':
                    rows = repo.list_warehouses()
                    body = "<h2>Kho</h2><div class='card'><h3>Thêm kho</h3><form method='post' action='/warehouses/create'><div class='row'><div><label>Mã</label><input name='code' required></div><div><label>Tên</label><input name='name' required></div><div><label>Vị trí</label><input name='location'></div></div><p><button>Lưu</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Tên</th><th>Vị trí</th></tr>" + ''.join(f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['name'])}</td><td>{esc(r.get('location'))}</td></tr>" for r in rows) + "</table></div>"
                    return self._send(layout('Kho', body, user))
                if path == '/stock':
                    eqs = repo.list_equipment(); whs = repo.list_warehouses(); bals = repo.list_balances(); movs = repo.list_movements(100)
                    def opts(rows, label):
                        return ''.join(f"<option value='{r['id']}'>{esc(r.get('code',''))} - {esc(r.get('name', r.get('full_name','')))}</option>" for r in rows)
                    body = "<h2>Nhập / Xuất / Tồn kho</h2><div class='card'><h3>Nhập kho</h3><form method='post' action='/stock/in'><div class='row'>"
                    body += f"<div><label>Thiết bị</label><select name='equipment_id'>{opts(eqs,'')}</select></div>"
                    body += f"<div><label>Kho</label><select name='warehouse_id'>{opts(whs,'')}</select></div>"
                    body += "<div><label>Số lượng</label><input name='quantity' type='number' min='1' required></div><div><label>Ghi chú</label><input name='note'></div></div><p><button>Nhập kho</button></p></form></div>"
                    body += "<div class='card'><h3>Xuất kho</h3><form method='post' action='/stock/out'><div class='row'>"
                    body += f"<div><label>Thiết bị</label><select name='equipment_id'>{opts(eqs,'')}</select></div>"
                    body += f"<div><label>Kho</label><select name='warehouse_id'>{opts(whs,'')}</select></div>"
                    body += "<div><label>Số lượng</label><input name='quantity' type='number' min='1' required></div><div><label>Ghi chú</label><input name='note'></div></div><p><button>Xuất kho</button></p></form></div>"
                    body += "<div class='card'><h3>Tồn kho</h3><table><tr><th>Kho</th><th>Mã TB</th><th>Tên TB</th><th>Số lượng</th></tr>" + ''.join(f"<tr><td>{esc(r['warehouse_name'])}</td><td>{esc(r['equipment_code'])}</td><td>{esc(r['equipment_name'])}</td><td>{r['quantity']}</td></tr>" for r in bals) + "</table></div>"
                    body += "<div class='card'><h3>Giao dịch gần đây</h3><table><tr><th>Thời gian</th><th>Loại</th><th>Thiết bị</th><th>Kho</th><th>SL</th><th>Ghi chú</th></tr>" + ''.join(f"<tr><td>{esc(r['created_at'])}</td><td>{esc(r['movement_type'])}</td><td>{esc(r['equipment_name'])}</td><td>{esc(r.get('warehouse_name'))}</td><td>{r['quantity']}</td><td>{esc(r.get('note'))}</td></tr>" for r in movs) + "</table></div>"
                    return self._send(layout('Kho/Tồn', body, user))
                if path == '/assignments':
                    emps = repo.list_employees(); eqs = repo.list_equipment(); whs = repo.list_warehouses(); rows = repo.list_assignments()
                    body = "<h2>Cấp phát / Thu hồi</h2><div class='card'><h3>Cấp phát thiết bị</h3><form method='post' action='/assignments/create'><div class='row'>"
                    body += "<div><label>Mã phiếu</label><input name='code' required placeholder='CP-001'></div>"
                    body += "<div><label>Nhân viên</label><select name='employee_id'>" + ''.join(f"<option value='{e['id']}'>{esc(e['code'])} - {esc(e['full_name'])}</option>" for e in emps) + "</select></div>"
                    body += "<div><label>Thiết bị</label><select name='equipment_id'>" + ''.join(f"<option value='{e['id']}'>{esc(e['code'])} - {esc(e['name'])}</option>" for e in eqs) + "</select></div>"
                    body += "<div><label>Kho xuất</label><select name='warehouse_id'>" + ''.join(f"<option value='{w['id']}'>{esc(w['name'])}</option>" for w in whs) + "</select></div>"
                    body += "<div><label>Số lượng</label><input name='quantity' type='number' min='1' required></div>"
                    body += "<div><label>Ngày cấp</label><input name='assigned_date' type='date' required></div>"
                    body += "</div><p><button>Cấp phát</button></p></form></div>"
                    body += "<div class='card'><h3>Thu hồi</h3><form method='post' action='/assignments/return'><div class='row'><div><label>ID phiếu cấp phát</label><input name='assignment_id' type='number' required></div><div><label>Số lượng trả</label><input name='quantity' type='number' min='1' required></div><div><label>Ngày trả</label><input name='return_date' type='date' required></div><div><label>Tình trạng</label><input name='condition_note'></div></div><p><button>Thu hồi</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách phiếu</h3><table><tr><th>ID</th><th>Mã</th><th>Nhân viên</th><th>Thiết bị</th><th>Kho</th><th>SL</th><th>Đã trả</th><th>Trạng thái</th></tr>"
                    for r in rows: body += f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['employee_name'])}</td><td>{esc(r['equipment_name'])}</td><td>{esc(r['warehouse_name'])}</td><td>{r['quantity']}</td><td>{r['returned_qty']}</td><td>{esc(r['status'])}</td></tr>"
                    body += "</table></div>"
                    return self._send(layout('Cấp phát', body, user))
                if path == '/maintenance':
                    eqs = repo.list_equipment(); rows = repo.list_maintenance()
                    body = "<h2>Bảo trì / Sửa chữa</h2><div class='card'><h3>Tạo phiếu</h3><form method='post' action='/maintenance/create'><div class='row'>"
                    body += "<div><label>Mã phiếu</label><input name='code' required placeholder='BT-001'></div>"
                    body += "<div><label>Thiết bị</label><select name='equipment_id'>" + ''.join(f"<option value='{e['id']}'>{esc(e['code'])} - {esc(e['name'])}</option>" for e in eqs) + "</select></div>"
                    body += "<div><label>Loại</label><select name='maintenance_type'><option value='MAINTENANCE'>Bảo trì</option><option value='REPAIR'>Sửa chữa</option></select></div>"
                    body += "<div><label>Ngày yêu cầu</label><input name='requested_date' type='date' required></div>"
                    body += "</div><label>Mô tả</label><textarea name='description'></textarea><p><button>Lưu</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Thiết bị</th><th>Loại</th><th>Trạng thái</th><th>Ngày YC</th></tr>"
                    for r in rows: body += f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['equipment_name'])}</td><td>{esc(r['maintenance_type'])}</td><td>{esc(r['status'])}</td><td>{esc(r['requested_date'])}</td></tr>"
                    body += "</table></div>"
                    return self._send(layout('Bảo trì', body, user))
                if path == '/transfers':
                    eqs=repo.list_equipment(); whs=repo.list_warehouses(); rows=repo.list_transfers()
                    body = "<h2>Điều chuyển thiết bị</h2><div class='card'><h3>Tạo phiếu điều chuyển</h3><form method='post' action='/transfers/create'><div class='row'>"
                    body += "<div><label>Mã phiếu</label><input name='code' required placeholder='DC-001'></div>"
                    body += "<div><label>Thiết bị</label><select name='equipment_id'>" + ''.join(f"<option value='{e['id']}'>{esc(e['code'])} - {esc(e['name'])}</option>" for e in eqs) + "</select></div>"
                    body += "<div><label>Từ kho</label><select name='from_warehouse_id'>" + ''.join(f"<option value='{w['id']}'>{esc(w['name'])}</option>" for w in whs) + "</select></div>"
                    body += "<div><label>Đến kho</label><select name='to_warehouse_id'>" + ''.join(f"<option value='{w['id']}'>{esc(w['name'])}</option>" for w in whs) + "</select></div>"
                    body += "<div><label>Số lượng</label><input type='number' min='1' name='quantity' required></div><div><label>Ngày điều chuyển</label><input type='date' name='transfer_date' required></div></div><label>Ghi chú</label><input name='note'><p><button>Điều chuyển</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Thiết bị</th><th>Từ kho</th><th>Đến kho</th><th>SL</th><th>Ngày</th></tr>" + ''.join(f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['equipment_name'])}</td><td>{esc(r['from_name'])}</td><td>{esc(r['to_name'])}</td><td>{r['quantity']}</td><td>{esc(r['transfer_date'])}</td></tr>" for r in rows) + "</table></div>"
                    return self._send(layout('Điều chuyển', body, user))
                if path == '/disposals':
                    eqs=repo.list_equipment(); whs=repo.list_warehouses(); rows=repo.list_disposals()
                    body = "<h2>Thanh lý thiết bị</h2><div class='card'><h3>Tạo phiếu thanh lý</h3><form method='post' action='/disposals/create'><div class='row'>"
                    body += "<div><label>Mã phiếu</label><input name='code' required placeholder='TL-001'></div>"
                    body += "<div><label>Thiết bị</label><select name='equipment_id'>" + ''.join(f"<option value='{e['id']}'>{esc(e['code'])} - {esc(e['name'])}</option>" for e in eqs) + "</select></div>"
                    body += "<div><label>Kho (trừ tồn nếu có)</label><select name='warehouse_id'><option value=''>--Không trừ kho--</option>" + ''.join(f"<option value='{w['id']}'>{esc(w['name'])}</option>" for w in whs) + "</select></div>"
                    body += "<div><label>Số lượng</label><input type='number' min='1' name='quantity' required></div><div><label>Ngày thanh lý</label><input type='date' name='disposal_date' required></div><div><label>Người duyệt</label><input name='approved_by'></div></div><label>Lý do</label><input name='reason'><p><button>Lưu thanh lý</button></p></form></div>"
                    body += "<div class='card'><h3>Danh sách</h3><table><tr><th>ID</th><th>Mã</th><th>Thiết bị</th><th>Kho</th><th>SL</th><th>Ngày</th><th>Lý do</th></tr>" + ''.join(f"<tr><td>{r['id']}</td><td>{esc(r['code'])}</td><td>{esc(r['equipment_name'])}</td><td>{esc(r.get('warehouse_name'))}</td><td>{r['quantity']}</td><td>{esc(r['disposal_date'])}</td><td>{esc(r.get('reason'))}</td></tr>" for r in rows) + "</table></div>"
                    return self._send(layout('Thanh lý', body, user))
                if path == '/reports':
                    c = repo.dashboard_counts()
                    body = "<h2>Báo cáo / Thống kê</h2><div class='grid'>"
                    for k,v in [('Nhân viên',c['employees']),('Phòng ban',c['departments']),('Thiết bị',c['equipment']),('Kho',c['warehouses']),('Cấp phát đang giữ',c['assignments_active']),('Bảo trì đang mở',c['maintenance_open']),('Phiếu điều chuyển',c['transfers']),('Phiếu thanh lý',c['disposals'])]:
                        body += f"<div class='stat'><div class='muted'>{esc(k)}</div><div class='n'>{v}</div></div>"
                    body += "</div><div class='card'><h3>Xuất dữ liệu</h3><p><a class='btn' href='/export.csv?table=employees'>CSV nhân viên</a> <a class='btn' href='/export.csv?table=equipment'>CSV thiết bị</a> <a class='btn' href='/export.csv?table=assignments'>CSV cấp phát</a> <a class='btn' href='/export.csv?table=stock_movements'>CSV giao dịch kho</a></p></div>"
                    return self._send(layout('Báo cáo', body, user))
                if path == '/export.csv':
                    import csv, io
                    table = (qs.get('table') or [''])[0]
                    allowed = {'employees':'SELECT * FROM employees','equipment':'SELECT * FROM equipment','assignments':'SELECT * FROM assignments','stock_movements':'SELECT * FROM stock_movements'}
                    if table not in allowed: return self._send(layout('Lỗi','<div class=card>Bảng không hợp lệ.</div>', user),400)
                    rows = repo.rows(allowed[table])
                    out = io.StringIO(); w = csv.DictWriter(out, fieldnames=list(rows[0].keys()) if rows else ['empty']); w.writeheader(); w.writerows(rows)
                    b = out.getvalue().encode('utf-8-sig')
                    self.send_response(200); self.send_header('Content-Type','text/csv; charset=utf-8'); self.send_header('Content-Disposition', f'attachment; filename="{table}.csv"'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b); return
                if path == '/backup':
                    import os
                    body = f"<h2>Sao lưu / Phục hồi</h2><div class='card'><p>DB hiện tại: <code>{esc(app_state.db_file)}</code></p><p>Kích thước: {os.path.getsize(app_state.db_file) if os.path.exists(app_state.db_file) else 0} bytes</p><p><a class='btn' href='/backup/download'>Tải bản sao DB (.db)</a></p><p class='muted'>Phục hồi: dừng ứng dụng, thay file data/hem.db bằng bản sao đã lưu (giữ bản backup cũ).</p></div>"
                    return self._send(layout('Sao lưu', body, user))
                if path == '/backup/download':
                    import os
                    dbf = app_state.db_file
                    if not os.path.exists(dbf): return self._send(layout('Lỗi','<div class=card>Không thấy DB.</div>',user),404)
                    b = open(dbf,'rb').read()
                    self.send_response(200); self.send_header('Content-Type','application/octet-stream'); self.send_header('Content-Disposition','attachment; filename="hem_backup.db"'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b); return
                if path == '/audit':
                    rows = repo.list_audit(200)
                    body = "<h2>Nhật ký thao tác</h2><div class='card'><table><tr><th>Thời gian</th><th>User</th><th>Hành động</th><th>Đối tượng</th><th>ID</th><th>Chi tiết</th></tr>"
                    for r in rows: body += f"<tr><td>{esc(r['created_at'])}</td><td>{esc(r.get('username'))}</td><td>{esc(r['action'])}</td><td>{esc(r['entity'])}</td><td>{esc(r.get('entity_id'))}</td><td>{esc(r.get('detail'))}</td></tr>"
                    body += "</table></div>"
                    return self._send(layout('Nhật ký', body, user))

                return self._send(layout('Không tìm thấy', "<div class='card'>Trang không tồn tại.</div>", user), 404)
            finally:
                conn.commit()
                conn.close()
        except Exception as e:
            tb = traceback.format_exc(limit=3)
            return self._send(layout('Lỗi', f"<div class='card'><h2>Lỗi</h2><pre>{esc(tb)}</pre></div>", self._user()), 500)

    def do_POST(self):
        path, _ = self._parse()
        try:
            form = self._read_form()
            def f(k, default=''):
                v = form.get(k, [default])[0]
                return v
            def fint(k, default=None):
                v = f(k,'').strip()
                if v=='': return default
                return int(v)
            if path == '/login':
                conn = app_state.connect(); auth = AuthService(conn)
                try:
                    user = auth.login(f('username'), f('password'))
                    import secrets
                    sid = secrets.token_hex(24)
                    SESSIONS[sid] = user
                    conn.commit()
                    dest = '/change-password' if user.get('must_change_password') else '/'
                    return self._redirect(dest, [('Set-Cookie', f'{SESSION_COOKIE}={sid}; Path=/; HttpOnly')])
                except AuthError as e:
                    conn.close()
                    return self._send(render_login(str(e)), 401)
                finally:
                    try: conn.close()
                    except: pass
            if path == '/change-password':
                if self._need_login(): return
                user = self._user()
                oldp=f('old_password'); newp=f('new_password'); newp2=f('new_password2')
                if newp != newp2:
                    conn=app_state.connect(); conn.close()
                    return self._send(layout('Đổi mật khẩu', "<div class='card'><p class='err'>Mật khẩu mới nhập lại không khớp.</p><p><a href='/change-password'>Thử lại</a></p></div>", user), 400)
                conn = app_state.connect(); auth = AuthService(conn)
                try:
                    auth.change_password(user['id'], oldp, newp)
                    # refresh session
                    sid = self._cookies().get(SESSION_COOKIE)
                    u2 = Repo(conn).get_user(user['id'])
                    conn.commit()
                    if sid: SESSIONS[sid]=u2
                    conn.close()
                    return self._redirect('/')
                except Exception as e:
                    conn.close()
                    return self._send(layout('Đổi mật khẩu', f"<div class='card'><p class='err'>{esc(str(e))}</p><p><a href='/change-password'>Thử lại</a></p></div>", user), 400)
            if self._need_login(): return
            user = self._user()
            conn = app_state.connect(); repo = Repo(conn)
            try:
                if path == '/departments/create':
                    repo.create_department(f('code'), f('name'), None, user['id'])
                elif path == '/categories/create':
                    repo.create_category(f('code'), f('name'), user['id'])
                elif path == '/warehouses/create':
                    repo.create_warehouse(f('code'), f('name'), f('location'), user['id'])
                elif path == '/employees/create':
                    repo.create_employee({'code':f('code'),'full_name':f('full_name'),'phone':f('phone'),'email':f('email'),
                                          'department_id':fint('department_id'),'position_id':fint('position_id'),'status':'ACTIVE'}, user['id'])
                elif path == '/equipment/create':
                    repo.create_equipment({'code':f('code'),'name':f('name'),'category_id':fint('category_id'),'unit':f('unit','cái'),'status':'IN_STOCK','tracking_mode':'QUANTITY'}, user['id'])
                elif path == '/stock/in':
                    repo.record_stock_in(fint('equipment_id'), fint('warehouse_id'), fint('quantity',0), f('note'), user['id'])
                elif path == '/stock/out':
                    repo.record_stock_out(fint('equipment_id'), fint('warehouse_id'), fint('quantity',0), f('note'), user['id'])
                elif path == '/assignments/create':
                    repo.create_assignment(f('code'), fint('employee_id'), fint('equipment_id'), fint('warehouse_id'), fint('quantity',0), f('assigned_date'), None, f('note',''), user['id'])
                elif path == '/assignments/return':
                    repo.return_assignment(fint('assignment_id'), fint('quantity',0), f('return_date'), f('condition_note'), user['id'])
                elif path == '/maintenance/create':
                    repo.create_maintenance({'code':f('code'),'equipment_id':fint('equipment_id'),'maintenance_type':f('maintenance_type','MAINTENANCE'),'description':f('description'),'requested_date':f('requested_date'),'status':'OPEN'}, user['id'])
                elif path == '/transfers/create':
                    repo.create_transfer(f('code'), fint('equipment_id'), fint('from_warehouse_id'), fint('to_warehouse_id'), fint('quantity',0), f('transfer_date'), f('note'), user['id'])
                elif path == '/disposals/create':
                    repo.create_disposal(f('code'), fint('equipment_id'), fint('warehouse_id'), fint('quantity',0), f('disposal_date'), f('reason'), f('approved_by'), user['id'])
                else:
                    conn.close(); return self._send(layout('404', '<div class=card>Không tìm thấy.</div>', user), 404)
                conn.commit()
            except Exception as e:
                conn.rollback(); conn.close()
                return self._send(layout('Lỗi', f"<div class='card'><h3>Lỗi thao tác</h3><p>{esc(str(e))}</p><p><a href='{esc(path.rsplit('/',1)[0] or '/')}'>Quay lại</a></p></div>", user), 400)
            conn.close()
            target = {'/departments/create':'/departments','/categories/create':'/equipment','/warehouses/create':'/warehouses','/employees/create':'/employees','/equipment/create':'/equipment','/stock/in':'/stock','/stock/out':'/stock','/assignments/create':'/assignments','/assignments/return':'/assignments','/maintenance/create':'/maintenance','/transfers/create':'/transfers','/disposals/create':'/disposals'}.get(path,'/')
            return self._redirect(target)
        except Exception:
            tb = traceback.format_exc(limit=3)
            return self._send(layout('Lỗi', f"<div class='card'><pre>{esc(tb)}</pre></div>", self._user()), 500)

    def log_message(self, fmt, *args):
        pass


def run(host='127.0.0.1', port=8088, db_file=None):
    global app_state
    app_state = App(db_file=db_file)
    # init once
    conn = app_state.connect(); conn.close()
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"HEM running at http://{host}:{port}")
    print(f"DB: {app_state.db_file}")
    server.serve_forever()


if __name__ == '__main__':
    run()
