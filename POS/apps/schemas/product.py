from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class ProductBase(BaseModel):
    product_name: str = Field(..., max_length=50)
    barcode: str = Field(..., max_length=13)
    expiry_date: datetime
    category_id: int
    supplier_id: int
    cost_price: Decimal
    unit_price: Decimal
    stock_quantity: int = 0

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    product_name: Optional[str] = None
    barcode: Optional[str] = None
    expiry_date: Optional[datetime] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    cost_price: Optional[Decimal] = None
    unit_price: Optional[Decimal] = None
    stock_quantity: Optional[int] = None

class ProductResponse(ProductBase):
    product_id: int
    model_config = ConfigDict(from_attributes=True)