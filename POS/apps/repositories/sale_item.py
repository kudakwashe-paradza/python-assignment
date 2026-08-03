from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.sale_item import SaleItem
from apps.models.sale import Sale
from apps.models.product import Product
from apps.schemas.sale_item import SaleItemCreate, SaleItemUpdate


def get_all_sale_items(db: Session, skip: int = 0, limit: int = 100) -> List[SaleItem]:
    """Get all sale items."""
    return db.query(SaleItem).offset(skip).limit(limit).all()


def get_sale_item_by_id(db: Session, sale_item_id: int) -> SaleItem:
    """Get a single sale item by ID."""
    item = db.query(SaleItem).filter(SaleItem.sale_item_id == sale_item_id).first()
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Sale item with ID {sale_item_id} not found."
        )
    return item


def create_sale_item(db: Session, item_data: SaleItemCreate) -> SaleItem:
    """Create a sale item, check foreign keys, and deduct stock quantity."""
    
    sale = db.query(Sale).filter(Sale.sale_id == item_data.sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sale with ID {item_data.sale_id} does not exist."
        )


    product = db.query(Product).filter(Product.product_id == item_data.product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Product with ID {item_data.product_id} does not exist."
        )


    if product.stock_quantity < item_data.quantity_sold:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Insufficient stock for product '{product.product_name}'. Available: {product.stock_quantity}"
        )

    product.stock_quantity -= item_data.quantity_sold


    db_item = SaleItem(**item_data.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


def update_sale_item(db: Session, sale_item_id: int, item_data: SaleItemUpdate) -> SaleItem:
    """Update a sale item."""
    db_item = get_sale_item_by_id(db, sale_item_id)
    update_dict = item_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item


def delete_sale_item(db: Session, sale_item_id: int) -> bool:
    """Delete a sale item."""
    db_item = get_sale_item_by_id(db, sale_item_id)
    db.delete(db_item)
    db.commit()
    return True