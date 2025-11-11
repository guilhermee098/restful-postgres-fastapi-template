from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=255, description="User's full name")
    email: EmailStr = Field(..., description="User's email address")

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=255, description="User's full name")
    email: Optional[EmailStr] = Field(None, description="User's email address")

class UserResponse(UserBase):
    id: int = Field(..., description="User's unique identifier")
    created_at: datetime = Field(..., description="Timestamp when the user was created")
    updated_at: datetime = Field(..., description="Timestamp when the user was last updated")

    model_config = ConfigDict(from_attributes=True)

class UserListResponse(BaseModel):
    users: list[UserResponse]
    total: int
    page: int = 1
    per_page: int = 10