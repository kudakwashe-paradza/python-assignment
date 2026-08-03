from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class PaymentBase(BaseModel):
    sale_id: int
    payment_method: str = Field(..., max_length=30)
    payment_status: str = Field("SUCCESSFUL", max_length=20)
    tip_amount: Decimal = Decimal("0.00")

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    payment_method: Optional[str] = None
    payment_status: Optional[str] = None
    tip_amount: Optional[Decimal] = None

class PaymentResponse(PaymentBase):
    payment_id: int
    model_config = ConfigDict(from_attributes=True)