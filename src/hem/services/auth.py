from __future__ import annotations
from ..core.security import verify_password
from ..db.repo import Repo

class AuthError(Exception):
    pass

class AuthService:
    def __init__(self, conn):
        self.repo = Repo(conn)

    def login(self, username: str, password: str) -> dict:
        user = self.repo.get_user_by_username(username.strip())
        if not user:
            raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng")
        if not user['is_active']:
            raise AuthError("Tài khoản đã bị khóa")
        if not verify_password(password, user['password_hash']):
            raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng")
        self.repo.audit(user['id'], 'LOGIN', 'users', user['id'], 'Đăng nhập')
        self.repo.conn.commit()
        return user

    def change_password(self, user_id: int, old_password: str, new_password: str):
        user = self.repo.get_user(user_id)
        if not user:
            raise AuthError("Tài khoản không tồn tại")
        if not verify_password(old_password, user['password_hash']):
            raise AuthError("Mật khẩu cũ không đúng")
        from ..core.security import hash_password
        self.repo.update_password(user_id, hash_password(new_password), must_change=False, actor_id=user_id)
        self.repo.conn.commit()

    def require_role(self, user: dict, allowed: set[str]):
        if user.get('role_code') not in allowed:
            raise AuthError("Không có quyền thực hiện thao tác này")
