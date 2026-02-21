from pydantic import BaseModel
from datetime import datetime


class UserCreate(BaseModel):
    user_name: str
    password: str
    domain: str


class UserLogin(BaseModel):
    user_name: str
    password: str


class UserResponse(BaseModel):
    user_id: int
    user_name: str
    domain: str
    created_at: datetime

    class Config:
        from_attributes = True