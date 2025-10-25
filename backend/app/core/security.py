import time, jwt
from fastapi import Header, HTTPException, Depends
from typing import Optional
from app.core.config import settings

ALGO = "HS256"

def create_jwt(sub: str) -> str:
    now = int(time.time())
    payload = {"sub": sub, "iat": now, "exp": now + settings.JWT_TTL_SECONDS}
    return jwt.encode(payload, settings.JWT_SECRET, algorithm=ALGO)

def verify_jwt(token: str) -> dict:
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=[ALGO])
    except jwt.PyJWTError as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

def require_bearer(authorization: Optional[str] = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1]
    return verify_jwt(token)
