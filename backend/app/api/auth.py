from fastapi import APIRouter
from ..core.security import create_access_token, hash_password
from ..schemas.auth import LoginRequest, RegisterRequest, TokenResponse
router = APIRouter(prefix="/api/auth", tags=["auth"])
@router.post("/register", response_model=TokenResponse)
async def register(request: RegisterRequest):
    hash_password(request.password)
    return TokenResponse(access_token=create_access_token(request.email))
@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest): return TokenResponse(access_token=create_access_token(request.email))
