from __future__ import annotations
import argparse
from .ui.server import run
from .db.connection import init_db_file
from .core.config import db_path

def main():
    p = argparse.ArgumentParser(description='HEM - Human & Equipment Management (offline-first)')
    p.add_argument('--host', default='127.0.0.1')
    p.add_argument('--port', type=int, default=8088)
    p.add_argument('--db', default=None)
    p.add_argument('--init-db', action='store_true', help='Chỉ khởi tạo DB rồi thoát')
    args = p.parse_args()
    if args.init_db:
        path = init_db_file(args.db)
        print(f'Đã khởi tạo DB: {path}')
        return
    run(host=args.host, port=args.port, db_file=args.db)

if __name__ == '__main__':
    main()
