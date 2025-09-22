# app/security.py
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from argon2 import PasswordHasher, exceptions as argon2_exc
from app.core.config import settings

# configure Argon2id hasher
ph = PasswordHasher(
    time_cost=3,        # number of iterations
    memory_cost=64 * 1024,  # 64 MB
    parallelism=2,      # threads
)

def hash_password(p: str) -> str:
    return ph.hash(p)

def verify_password(p: str, hp: str) -> bool:
    try:
        return ph.verify(hp, p)
    except argon2_exc.VerifyMismatchError:
        return False

def create_access_token(user_id: int, token_version: int) -> str:
    now = datetime.now(timezone.utc)
    exp = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": str(user_id),
        "iat": int(now.timestamp()),
        "exp": int(exp.timestamp()),
    }
    secret = settings.JWT_SECRET
    return jwt.encode(payload, secret, algorithm=settings.JWT_ALG)

def decode_token(token: str) -> dict | None:
    try:
        secret = settings.JWT_SECRET
        return jwt.decode(token, secret, algorithms=[settings.JWT_ALG])
    except JWTError:
        return None
