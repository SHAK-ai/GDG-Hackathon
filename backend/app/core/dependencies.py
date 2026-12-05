from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from ..core.config import get_settings
from ..models.database import connection

bearer = HTTPBearer(auto_error=False)
def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer)) -> dict:
    if not credentials: raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Bearer token required")
    try: payload = jwt.decode(credentials.credentials, get_settings().jwt_secret, algorithms=["HS256"])
    except JWTError: raise HTTPException(status_code=401, detail="Invalid token")
    with connection() as conn:
        row = conn.execute("SELECT id, email FROM users WHERE id = ?", (payload.get("sub"),)).fetchone()
    if not row: raise HTTPException(status_code=401, detail="User not found")
    return dict(row)
