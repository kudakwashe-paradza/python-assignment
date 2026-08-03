from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.payment import Payment
from apps.models.sale import Sale
from apps.schemas.payment import PaymentCreate, PaymentUpdate


def get_all_payments(db: Session, skip: int = 0, limit: int = 100) -> List[Payment]:
    """Retrieve a list of all payment records."""
    return db.query(Payment).offset(skip).limit(limit).all()


def get_payment_by_id(db: Session, payment_id: int) -> Payment:
    """Retrieve a single payment record by ID."""
    payment = db.query(Payment).filter(Payment.payment_id == payment_id).first()
    if not payment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Payment record with ID {payment_id} not found."
        )
    return payment


def create_payment(db: Session, payment_data: PaymentCreate) -> Payment:
    """Record a new payment for a sale."""
    # Verify foreign key existence
    sale = db.query(Sale).filter(Sale.sale_id == payment_data.sale_id).first()
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Sale with ID {payment_data.sale_id} does not exist."
        )

    db_payment = Payment(**payment_data.model_dump())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment


def update_payment(db: Session, payment_id: int, payment_data: PaymentUpdate) -> Payment:
    """Update a payment record."""
    db_payment = get_payment_by_id(db, payment_id)
    update_dict = payment_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_payment, key, value)

    db.commit()
    db.refresh(db_payment)
    return db_payment


def delete_payment(db: Session, payment_id: int) -> bool:
    """Delete a payment record."""
    db_payment = get_payment_by_id(db, payment_id)
    db.delete(db_payment)
    db.commit()
    return True