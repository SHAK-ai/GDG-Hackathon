from fastapi import APIRouter
from datetime import datetime, timezone
from uuid import uuid4
import sqlite3
from fastapi import HTTPException
from ..core.security import create_access_token, hash_password, verify_password
from ..models.database import connection
from ..schemas.auth import LoginRequest, RegisterRequest, TokenResponse
router = APIRouter(prefix="/api/auth", tags=["auth"])
@router.post("/register", response_model=TokenResponse)
async def register(request: RegisterRequest):
    user_id = str(uuid4())
    try:
        with connection() as conn: conn.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (user_id, request.email, hash_password(request.password), datetime.now(timezone.utc).isoformat()))
    except sqlite3.IntegrityError: raise HTTPException(status_code=409, detail="Email already registered")
    return TokenResponse(access_token=create_access_token(user_id))
@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    with connection() as conn: row = conn.execute("SELECT id, password_hash FROM users WHERE email = ?", (request.email,)).fetchone()
    if not row or not verify_password(request.password, row["password_hash"]): raise HTTPException(status_code=401, detail="Invalid credentials")
    return TokenResponse(access_token=create_access_token(row["id"]))
