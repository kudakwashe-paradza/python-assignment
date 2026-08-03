from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(40), nullable=False)
    contact_name = Column(String(40), nullable=False)
    phone_number = Column(String(20), nullable=False)
    email = Column(String(50), nullable=False)
    physical_address = Column(String(100), nullable=False)

    products = relationship("Product", back_populates="supplier")