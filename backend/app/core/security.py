from datetime import datetime, timedelta, timezone
from cryptography.fernet import Fernet
from jose import jwt
from passlib.context import CryptContext
from .config import get_settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_password(password: str) -> str: return pwd_context.hash(password)
def verify_password(password: str, hashed: str) -> bool: return pwd_context.verify(password, hashed)
def create_access_token(subject: str) -> str:
    now = datetime.now(timezone.utc)
    return jwt.encode({"sub": subject, "iat": now, "exp": now + timedelta(minutes=30)}, get_settings().jwt_secret, algorithm="HS256")
def encrypt_text(value: str) -> str: return Fernet(get_settings().encryption_key.encode()).encrypt(value.encode()).decode()
def decrypt_text(value: str) -> str: return Fernet(get_settings().encryption_key.encode()).decrypt(value.encode()).decode()
