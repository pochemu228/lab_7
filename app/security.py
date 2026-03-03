from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials, HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Optional
from config import USERS_DB, API_TOKENS


security_basic = HTTPBasic(
    scheme_name="Basic Authentication",
    description="Enter your username and password",
    auto_error=False
)

security_bearer = HTTPBearer(
    scheme_name="API Token Authentication",
    description="Enter your Bearer token",
    auto_error=False
)


async def verify_basic_auth(credentials: Optional[HTTPBasicCredentials] = Depends(security_basic)):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Basic"},
        )

    username = credentials.username
    password = credentials.password

    if username not in USERS_DB or USERS_DB[username] != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Basic"},
        )

    return {
        "username": username,
        "authenticated": True
    }


async def verify_bearer_token(credentials: Optional[HTTPAuthorizationCredentials] = Depends(security_bearer)):
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = credentials.credentials
    if token not in API_TOKENS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {
        "username": API_TOKENS[token],
        "token": token
    }