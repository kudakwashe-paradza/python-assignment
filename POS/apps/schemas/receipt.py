from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

class ReceiptBase(BaseModel):
    sale_id: int
    receipt_number: str = Field(..., max_length=50)
    delivery_method: str = Field(..., max_length=50)
    is_voided: bool = False

class ReceiptCreate(ReceiptBase):
    pass

class ReceiptUpdate(BaseModel):
    receipt_number: Optional[str] = None
    delivery_method: Optional[str] = None
    is_voided: Optional[bool] = None

class ReceiptResponse(ReceiptBase):
    receipt_id: int
    issued_at: datetime
    model_config = ConfigDict(from_attributes=True)