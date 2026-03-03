# routers/auth_demo.py
from fastapi import APIRouter, Depends
from security import verify_basic_auth, verify_bearer_token
from config import USERS_DB, API_TOKENS

router = APIRouter()

@router.get("/info")
async def auth_info():
    """
    Информация о доступных методах аутентификации
    """
    return {
        "basic_auth": {
            "description": "Username and password authentication",
            "available_users": list(USERS_DB.keys()),
            "note": "Passwords are stored in plain text for demonstration"
        },
        "bearer_token": {
            "description": "Token-based authentication (demonstration)",
            "available_tokens": list(API_TOKENS.keys()),
            "note": "For demonstration only - do not use in production"
        }
    }

@router.get("/protected/basic")
async def protected_basic(user_info: dict = Depends(verify_basic_auth)):
    """
    Демонстрационный endpoint, защищенный Basic Auth
    """
    return {
        "message": f"Hello {user_info['username']}!",
        "auth_type": "Basic Authentication",
        "access": "granted"
    }

@router.get("/protected/bearer")
async def protected_bearer(user_info: dict = Depends(verify_bearer_token)):
    """
    Демонстрационный endpoint, защищенный Bearer Token
    """
    return {
        "message": f"Hello {user_info['username']}!",
        "auth_type": "Bearer Token",
        "access": "granted"
    }