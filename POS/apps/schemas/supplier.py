from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class SupplierBase(BaseModel):
    company_name: str = Field(..., max_length=40)
    contact_name: str = Field(..., max_length=40)
    phone_number: str = Field(..., max_length=20)
    email: EmailStr
    physical_address: str = Field(..., max_length=100)

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    company_name: Optional[str] = None
    contact_name: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[EmailStr] = None
    physical_address: Optional[str] = None

class SupplierResponse(SupplierBase):
    supplier_id: int
    model_config = ConfigDict(from_attributes=True)