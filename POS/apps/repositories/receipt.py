from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.receipt import Receipt
from apps.models.sale import Sale
from apps.schemas.receipt import ReceiptCreate, ReceiptUpdate


def get_all_receipts(db: Session, skip: int = 0, limit: int = 100) -> List[Receipt]:
    """Retrieve all generated receipts."""
    return db.query(Receipt).offset(skip).limit(limit).all()


def get_receipt_by_id(db: Session, receipt_id: int) -> Receipt:
    """Retrieve a single receipt by ID."""
    receipt = db.query(Receipt).filter(Receipt.receipt_id == receipt_id).first()
    if not receipt:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Receipt with ID {receipt_id} not found."
        )
    return receipt


def get_receipt_by_sale_id(db: Session, sale_id: int) -> Receipt:
    """Retrieve a receipt by associated Sale ID."""
    receipt = db.query(Receipt).filter(Receipt.sale_id == sale_id).first()
    if not receipt:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Receipt for Sale ID {sale_id} not found."
        )
    return receipt


def create_receipt(db: Session, receipt_data: ReceiptCreate) -> Receipt:
    """Generate a new receipt for a sale."""
    # Verify sale exists
    sale = db.query(Sale).filter(Sale.sale_id == receipt_data.sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sale with ID {receipt_data.sale_id} does not exist."
        )

    db_receipt = Receipt(**receipt_data.model_dump())
    db.add(db_receipt)
    db.commit()
    db.refresh(db_receipt)
    return db_receipt


def update_receipt(db: Session, receipt_id: int, receipt_data: ReceiptUpdate) -> Receipt:
    """Update a receipt record."""
    db_receipt = get_receipt_by_id(db, receipt_id)
    update_dict = receipt_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_receipt, key, value)

    db.commit()
    db.refresh(db_receipt)
    return db_receipt


def delete_receipt(db: Session, receipt_id: int) -> bool:
    """Delete a receipt record."""
    db_receipt = get_receipt_by_id(db, receipt_id)
    db.delete(db_receipt)
    db.commit()
    return True