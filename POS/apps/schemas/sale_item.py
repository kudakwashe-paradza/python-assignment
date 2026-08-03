from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

class SaleItemBase(BaseModel):
    product_id: int
    quantity_sold: int
    unit_price_at_sale: Decimal
    item_discount: Decimal = Decimal("0.00")
    sub_total: Decimal

class SaleItemCreate(SaleItemBase):
    sale_id: int

class SaleItemUpdate(BaseModel):
    product_id: Optional[int] = None
    quantity_sold: Optional[int] = None
    unit_price_at_sale: Optional[Decimal] = None
    item_discount: Optional[Decimal] = None
    sub_total: Optional[Decimal] = None

class SaleItemResponse(SaleItemBase):
    sale_item_id: int
    sale_id: int
    model_config = ConfigDict(from_attributes=True)