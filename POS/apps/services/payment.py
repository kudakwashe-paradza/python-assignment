from sqlalchemy.orm import Session
from apps.models.payment import Payment as PaymentModel
from apps.models.sale import Sale as SaleModel

from apps.schemas import payment as schemas
from fastapi import HTTPException, status

def get_payments(db: Session, skip: int = 0, limit: int = 100):
    return db.query(PaymentModel).offset(skip).limit(limit).all()

def get_payment_by_id(db: Session, payment_id: int):
    payment = db.query(PaymentModel).filter(PaymentModel.payment_id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment record not found")
    return payment

def create_payment(db: Session, payment: schemas.PaymentCreate):
    # Verify sale_id existence
    if not db.query(SaleModel).filter(SaleModel.sale_id == payment.sale_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced sale_id does not exist.")
    
    if db.query(PaymentModel).filter(PaymentModel.sale_id == payment.sale_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A payment already exists for this sale.")

    db_payment = PaymentModel(**payment.model_dump())
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def update_payment(db: Session, payment_id: int, payment: schemas.PaymentUpdate):
    db_payment = get_payment_by_id(db, payment_id)
    for key, value in payment.model_dump(exclude_unset=True).items():
        setattr(db_payment, key, value)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def delete_payment(db: Session, payment_id: int):
    db_payment = get_payment_by_id(db, payment_id)
    db.delete(db_payment)
    db.commit()
    return True