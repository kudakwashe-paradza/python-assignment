import uuid
from datetime import datetime
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Sale(Base):
    __tablename__ = "sales"

    sale_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    
    
    user_id = Column(String(36), ForeignKey("users.user_id"), nullable=False)
    
    sale_date_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    subtotal_amount = Column(Numeric(10, 2), nullable=False)
    tax_amount = Column(Numeric(10, 2), default=0.00, nullable=False)
    discount_applied = Column(Numeric(10, 2), default=0.00, nullable=False)
    total_amount = Column(Numeric(10, 2), nullable=False)

    user = relationship("User", back_populates="sales")
    customer = relationship("Customer", back_populates="sales")
    payment = relationship("Payment", back_populates="sales")