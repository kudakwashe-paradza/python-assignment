from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.sale import Sale
from apps.models.customer import Customer
from apps.models.user import User
from apps.schemas.sale import SaleCreate, SaleUpdate


def get_all_sales(db: Session, skip: int = 0, limit: int = 100) -> List[Sale]:
    """Retrieve a list of all sales with pagination."""
    return db.query(Sale).offset(skip).limit(limit).all()


def get_sale_by_id(db: Session, sale_id: int) -> Sale:
    """Retrieve a single sale by its primary key ID."""
    sale = db.query(Sale).filter(Sale.sale_id == sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sale with ID {sale_id} not found."
        )
    return sale


def create_sale(db: Session, sale_data: SaleCreate) -> Sale:
    """Create a new sale after validating foreign key references."""

    customer = db.query(Customer).filter(Customer.customer_id == sale_data.customer_id).first()
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Customer with ID {sale_data.customer_id} does not exist."
        )


    user = db.query(User).filter(User.user_id == sale_data.user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"User/Cashier with ID {sale_data.user_id} does not exist."
        )

    sale_dict = sale_data.model_dump(exclude={"sale_items"})
    db_sale = Sale(**sale_dict)
    
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale


def update_sale(db: Session, sale_id: int, sale_data: SaleUpdate) -> Sale:
    """Update sale details."""
    db_sale = get_sale_by_id(db, sale_id)
    update_dict = sale_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_sale, key, value)

    db.commit()
    db.refresh(db_sale)
    return db_sale


def delete_sale(db: Session, sale_id: int) -> bool:
    """Delete a sale transaction record."""
    db_sale = get_sale_by_id(db, sale_id)
    db.delete(db_sale)
    db.commit()
    return True