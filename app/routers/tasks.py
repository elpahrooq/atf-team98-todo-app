
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, TodoList, TodoItem
from app.schemas import (
    TodoListCreate,
    TodoListResponse,
    TodoItemCreate,
    TodoItemResponse
)

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post("/lists/{user_id}", response_model=TodoListResponse)
def create_list(
    user_id: int,
    todo_list: TodoListCreate,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_list = TodoList(
        name=todo_list.name,
        user_id=user_id
    )

    db.add(new_list)
    db.commit()
    db.refresh(new_list)

    return new_list


@router.get("/lists/{user_id}", response_model=list[TodoListResponse])
def get_user_lists(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return db.query(TodoList).filter(
        TodoList.user_id == user_id
    ).all()


@router.post(
    "/lists/{list_id}/items",
    response_model=TodoItemResponse
)
def create_item(
    list_id: int,
    item: TodoItemCreate,
    db: Session = Depends(get_db)
):
    todo_list = db.query(TodoList).filter(
        TodoList.id == list_id
    ).first()

    if not todo_list:
        raise HTTPException(status_code=404, detail="List not found")

    new_item = TodoItem(
        title=item.title,
        list_id=list_id
    )

    db.add(new_item)
    db.commit()
    db.refresh(new_item)

    return new_item


@router.get(
    "/lists/{list_id}/items",
    response_model=list[TodoItemResponse]
)
def get_list_items(
    list_id: int,
    db: Session = Depends(get_db)
):
    todo_list = db.query(TodoList).filter(
        TodoList.id == list_id
    ).first()

    if not todo_list:
        raise HTTPException(status_code=404, detail="List not found")

    return db.query(TodoItem).filter(
        TodoItem.list_id == list_id
    ).all()
