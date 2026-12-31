
from pydantic import BaseModel
from datetime import datetime


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    class Config:
        orm_mode = True


class TodoListCreate(BaseModel):
    name: str


class TodoListResponse(BaseModel):
    id: int
    name: str
    user_id: int

    class Config:
        orm_mode = True


class TodoItemCreate(BaseModel):
    title: str


class TodoItemResponse(BaseModel):
    id: int
    title: str
    is_completed: bool
    list_id: int

    class Config:
        orm_mode = True
