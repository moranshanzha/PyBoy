from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class GameCategory(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    created_at: datetime

    class Config:
        orm_mode = True

class GameBase(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = None
    category_id: Optional[int] = None
    developer: Optional[str] = None
    publisher: Optional[str] = None
    release_date: Optional[datetime] = None
    icon_url: Optional[str] = None
    banner_url: Optional[str] = None
    is_active: Optional[bool] = True

class GameCreate(GameBase):
    pass

class GameUpdate(GameBase):
    pass

class Game(GameBase):
    id: int
    created_at: datetime
    updated_at: datetime
    category: Optional[GameCategory] = None

    class Config:
        orm_mode = True

class UserGameSaveBase(BaseModel):
    save_data: str
    save_name: Optional[str] = Field("Auto Save", max_length=100)

class UserGameSaveCreate(UserGameSaveBase):
    game_id: int

class UserGameSave(UserGameSaveBase):
    id: int
    user_id: int
    game_id: int
    created_at: datetime
    updated_at: datetime
    game: Optional[Game] = None

    class Config:
        orm_mode = True
