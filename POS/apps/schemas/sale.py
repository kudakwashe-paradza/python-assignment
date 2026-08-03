from datetime import datetime
from decimal import Decimal
from typing import Optional, List
from pydantic import BaseModel, ConfigDict
from apps.schemas.sale_item import SaleItemResponse, SaleItemCreate


class SaleBase(BaseModel):
    customer_id: int
    user_id: int
    subtotal_amount: Decimal
    tax_amount: Decimal = Decimal("0.00")
    discount_applied: Decimal = Decimal("0.00")
    total_amount: Decimal


class SaleCreate(SaleBase):
    sale_items: Optional[List[SaleItemCreate]] = []


class SaleUpdate(BaseModel):
    customer_id: Optional[int] = None
    user_id: Optional[int] = None
    subtotal_amount: Optional[Decimal] = None
    tax_amount: Optional[Decimal] = None
    discount_applied: Optional[Decimal] = None
    total_amount: Optional[Decimal] = None


class SaleResponse(SaleBase):
    sale_id: int
    sale_date_time: datetime
    sale_items: List[SaleItemResponse] = []

    model_config = ConfigDict(from_attributes=True)