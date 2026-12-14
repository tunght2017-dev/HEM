import os, tempfile, unittest, sqlite3
from pathlib import Path

from hem.core.security import hash_password, verify_password
from hem.db.connection import get_conn, init_db
from hem.db.seed import seed_defaults
from hem.db.repo import Repo

class TestSecurity(unittest.TestCase):
    def test_hash_and_verify(self):
        h = hash_password('Admin@123')
        self.assertTrue(verify_password('Admin@123', h))
        self.assertFalse(verify_password('wrong', h))
        self.assertIn('pbkdf2_sha256$', h)

    def test_short_password(self):
        with self.assertRaises(ValueError):
            hash_password('123')

class TestDB(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.tmp.close()
        self.conn = get_conn(self.tmp.name)
        init_db(self.conn)
        seed_defaults(self.conn)
        self.repo = Repo(self.conn)

    def tearDown(self):
        self.conn.close()
        os.unlink(self.tmp.name)

    def test_seed_admin_exists(self):
        u = self.repo.get_user_by_username('admin')
        self.assertIsNotNone(u)
        self.assertEqual(u['role_code'], 'ADMIN')

    def test_employee_crud(self):
        emp_id = self.repo.create_employee({'code':'NV001','full_name':'Nguyen Van A','status':'ACTIVE'}, actor_id=1)
        self.conn.commit()
        e = self.repo.get_employee(emp_id)
        self.assertEqual(e['code'],'NV001')
        rows = self.repo.list_employees('Nguyen')
        self.assertTrue(any(r['id']==emp_id for r in rows))

    def test_stock_in_out_and_balance(self):
        wh = self.repo.list_warehouses()[0]['id']
        cat = self.repo.list_categories()[0]['id']
        eq = self.repo.create_equipment({'code':'TB001','name':'May in','category_id':cat,'unit':'cái'}, actor_id=1)
        self.repo.record_stock_in(eq, wh, 10, 'Nhap', actor_id=1)
        self.conn.commit()
        self.assertEqual(self.repo.get_balance(eq, wh), 10)
        self.repo.record_stock_out(eq, wh, 3, 'Xuat', actor_id=1)
        self.conn.commit()
        self.assertEqual(self.repo.get_balance(eq, wh), 7)
        with self.assertRaises(ValueError):
            self.repo.record_stock_out(eq, wh, 99, 'Qua ton', actor_id=1)

    def test_assignment_and_return(self):
        wh = self.repo.list_warehouses()[0]['id']
        eq = self.repo.create_equipment({'code':'TB002','name':'Laptop','category_id':None,'unit':'cái'}, actor_id=1)
        emp = self.repo.create_employee({'code':'NV002','full_name':'Tran B','status':'ACTIVE'}, actor_id=1)
        self.repo.record_stock_in(eq, wh, 5, 'Nhap', actor_id=1)
        asg = self.repo.create_assignment('CP001', emp, eq, wh, 2, '2026-12-14', note='', actor_id=1)
        self.conn.commit()
        self.assertEqual(self.repo.get_balance(eq, wh), 3)
        self.repo.return_assignment(asg, 1, '2026-12-15', 'OK', actor_id=1)
        self.conn.commit()
        self.assertEqual(self.repo.get_balance(eq, wh), 4)
        a = self.repo.get_assignment(asg)
        self.assertEqual(a['status'], 'PARTIAL_RETURNED')
        self.repo.return_assignment(asg, 1, '2026-12-16', 'OK', actor_id=1)
        self.conn.commit()
        a = self.repo.get_assignment(asg)
        self.assertEqual(a['status'], 'RETURNED')
        with self.assertRaises(ValueError):
            self.repo.return_assignment(asg, 1, '2026-12-17', 'du', actor_id=1)

    def test_audit_log_written(self):
        self.repo.create_department('PB01','Phong HC', actor_id=1)
        self.conn.commit()
        logs = self.repo.list_audit()
        self.assertTrue(any(l['entity']=='departments' and l['action']=='CREATE' for l in logs))

if __name__ == '__main__':
    unittest.main()
