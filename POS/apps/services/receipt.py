from sqlalchemy.orm import Session
from apps.models import receipt as models, sale as sale_models
from apps.schemas import receipt as schemas
from fastapi import HTTPException, status

def get_receipts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Receipt).offset(skip).limit(limit).all()

def get_receipt_by_id(db: Session, receipt_id: int):
    receipt = db.query(models.Receipt).filter(models.Receipt.receipt_id == receipt_id).first()
    if not receipt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Receipt not found")
    return receipt

def create_receipt(db: Session, receipt: schemas.ReceiptCreate):
    if not db.query(sale_models.Sale).filter(sale_models.Sale.sale_id == receipt.sale_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced sale_id does not exist.")
    
    if db.query(models.Receipt).filter(models.Receipt.sale_id == receipt.sale_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Receipt already issued for this sale.")

    db_receipt = models.Receipt(**receipt.model_dump())
    db.add(db_receipt)
    db.commit()
    db.refresh(db_receipt)
    return db_receipt

def update_receipt(db: Session, receipt_id: int, receipt: schemas.ReceiptUpdate):
    db_receipt = get_receipt_by_id(db, receipt_id)
    for key, value in receipt.model_dump(exclude_unset=True).items():
        setattr(db_receipt, key, value)
    db.commit()
    db.refresh(db_receipt)
    return db_receipt

def delete_receipt(db: Session, receipt_id: int):
    db_receipt = get_receipt_by_id(db, receipt_id)
    db.delete(db_receipt)
    db.commit()
    return True