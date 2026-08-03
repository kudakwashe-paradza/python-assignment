from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Receipt(Base):
    __tablename__ = "receipts"

    receipt_id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.sale_id", ondelete="CASCADE"), unique=True, nullable=False)
    receipt_number = Column(String(50), unique=True, nullable=False)
    delivery_method = Column(String(50), nullable=False)
    issued_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    is_voided = Column(Boolean, default=False, nullable=False)

    sale = relationship("Sale", back_populates="receipt")