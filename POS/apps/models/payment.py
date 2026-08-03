from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Payment(Base):
    __tablename__ = "payments"

    payment_id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.sale_id", ondelete="CASCADE"), unique=True, nullable=False)
    payment_method = Column(String(30), nullable=False)
    payment_status = Column(String(20), default="SUCCESSFUL", nullable=False)
    tip_amount = Column(Numeric(10, 2), default=0.00, nullable=False)

    sales = relationship("Sale", back_populates="payment")