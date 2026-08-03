from uuid import UUID
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class UserBase(BaseModel):
    employee_code: str = Field(..., max_length=40)
    first_name: str = Field(..., max_length=30)
    last_name: str = Field(..., max_length=30)
    role: str = Field(..., max_length=20)
    is_active: bool = True

class UserCreate(UserBase):
    password_hash: str = Field(..., max_length=255)

class UserUpdate(BaseModel):
    employee_code: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: Optional[str] = None
    password_hash: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    user_id: UUID  # Pydantic accepts UUID strings and converts them seamlessly
    model_config = ConfigDict(from_attributes=True)