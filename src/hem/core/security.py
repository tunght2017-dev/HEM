from __future__ import annotations
import hashlib
import hmac
import os
import secrets

# PBKDF2-HMAC-SHA256; stdlib-only, safe for local offline app.
# NOT a plaintext password store.
ALGO = "pbkdf2_sha256"
ITERATIONS = 200_000


def hash_password(password: str, salt: bytes | None = None) -> str:
    if not isinstance(password, str) or len(password) < 6:
        raise ValueError("Mật khẩu phải có ít nhất 6 ký tự")
    salt = salt or secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"{ALGO}${ITERATIONS}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algo, iters_s, salt_hex, hash_hex = stored.split("$", 3)
        if algo != ALGO:
            return False
        iters = int(iters_s)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(hash_hex)
    except Exception:
        return False
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iters)
    return hmac.compare_digest(dk, expected)


def new_session_token() -> str:
    return secrets.token_hex(24)
