from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class User(BaseModel):
    id: int
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email: str = Field(..., max_length=100)
    full_name: str = Field(..., min_length=3, max_length=200)
    document_number: str = Field(..., max_length=10)
    password: str = Field(..., min_length=8)
    role: str = Field(default="user")

class UserUpdate(BaseModel):
    email: Optional[str] = Field(default=None, max_length=100)
    full_name: Optional[str] = Field(default=None, min_length=3, max_length=200)
    document_number: Optional[str] = Field(default=None, max_length=10)
    role: Optional[str] = Field(default=None)

class UserOut(BaseModel):
    id: int
    email: str
    full_name: str
    role: str

    model_config = ConfigDict(from_attributes=True)

class UserResponse(BaseModel):
    message: str
    user: UserOut

