# routers/items.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from security import verify_basic_auth

router = APIRouter()

# Временное хранилище данных
items_db: Dict[int, Dict[str, Any]] = {}
item_counter = 0


@router.get("/")
async def get_items():
    """
    Получение всех элементов (безопасный метод - без аутентификации)
    """
    return {
        "items": items_db,
        "count": len(items_db)
    }


@router.get("/{item_id}")
async def get_item(item_id: int):
    """
    Получение конкретного элемента (безопасный метод - без аутентификации)
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return items_db[item_id]


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_item(
        item: Dict[str, Any],
        user_info: dict = Depends(verify_basic_auth)  # Защищаем небезопасный метод
):
    """
    Создание нового элемента (небезопасный метод - требует Basic Auth)
    """
    global item_counter
    item_counter += 1

    new_item = {
        "id": item_counter,
        "data": item,
        "created_by": user_info["username"],
        "created_at": "2024-01-01T00:00:00"  # В реальности использовать datetime
    }

    items_db[item_counter] = new_item

    return {
        "message": f"Item created by {user_info['username']}",
        "item": new_item
    }


@router.put("/{item_id}")
async def update_item(
        item_id: int,
        item: Dict[str, Any],
        user_info: dict = Depends(verify_basic_auth)  # Защищаем небезопасный метод
):
    """
    Обновление элемента (небезопасный метод - требует Basic Auth)
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    items_db[item_id]["data"] = item
    items_db[item_id]["updated_by"] = user_info["username"]
    items_db[item_id]["updated_at"] = "2024-01-01T00:00:00"

    return {
        "message": f"Item {item_id} updated by {user_info['username']}",
        "item": items_db[item_id]
    }


@router.delete("/{item_id}")
async def delete_item(
        item_id: int,
        user_info: dict = Depends(verify_basic_auth)  # Защищаем небезопасный метод
):
    """
    Удаление элемента (небезопасный метод - требует Basic Auth)
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    deleted_item = items_db.pop(item_id)

    return {
        "message": f"Item {item_id} deleted by {user_info['username']}",
        "deleted_item": deleted_item
    }