from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import List, Optional

class Role(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True

class Permission(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True

class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(min_length=3, max_length=50)
    is_active: Optional[bool] = True
    is_superuser: Optional[bool] = False

class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=100)

class UserUpdate(UserBase):
    password: Optional[str] = Field(None, min_length=8, max_length=100)
    profile_image: Optional[str] = None

class User(UserBase):
    id: int
    is_verified: bool
    created_at: datetime
    updated_at: datetime
    roles: List[Role] = []
    profile_image: Optional[str] = None

    class Config:
        orm_mode = True

class UserInDB(User):
    hashed_password: str
