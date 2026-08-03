from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from apps.schemas import receipt as schemas
from apps.services import receipt as service

router = APIRouter(prefix="/receipts", tags=["Receipts"])

@router.post("/", response_model=schemas.ReceiptResponse, status_code=status.HTTP_201_CREATED)
def create_receipt(receipt: schemas.ReceiptCreate, db: Session = Depends(get_db)):
    return service.create_receipt(db, receipt)

@router.get("/", response_model=List[schemas.ReceiptResponse])
def read_receipts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_receipts(db, skip=skip, limit=limit)

@router.get("/{receipt_id}", response_model=schemas.ReceiptResponse)
def read_receipt(receipt_id: int, db: Session = Depends(get_db)):
    return service.get_receipt_by_id(db, receipt_id)

@router.put("/{receipt_id}", response_model=schemas.ReceiptResponse)
def update_receipt(receipt_id: int, receipt: schemas.ReceiptUpdate, db: Session = Depends(get_db)):
    return service.update_receipt(db, receipt_id, receipt)

@router.delete("/{receipt_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_receipt(receipt_id: int, db: Session = Depends(get_db)):
    service.delete_receipt(db, receipt_id)
    return None