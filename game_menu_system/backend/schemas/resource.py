from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class ResourceAccess(BaseModel):
    id: int
    user_id: int
    can_read: bool
    can_write: bool
    created_at: datetime

    class Config:
        orm_mode = True

class ResourceBase(BaseModel):
    filename: str = Field(max_length=255)
    original_filename: str = Field(max_length=255)
    file_type: str = Field(max_length=50)
    file_size: int
    storage_path: str = Field(max_length=255)
    url: str = Field(max_length=255)
    is_public: Optional[bool] = False
    version: Optional[int] = 1
    description: Optional[str] = Field(None, max_length=255)

class ResourceCreate(ResourceBase):
    owner_id: int

class ResourceUpdate(ResourceBase):
    pass

class Resource(ResourceBase):
    id: int
    created_at: datetime
    updated_at: datetime
    access_permissions: List[ResourceAccess] = []

    class Config:
        orm_mode = True
