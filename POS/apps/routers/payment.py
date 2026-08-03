from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from apps.schemas import payment as schemas
from apps.services import payment as service

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/", response_model=schemas.PaymentResponse, status_code=status.HTTP_201_CREATED)
def create_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db)):
    return service.create_payment(db, payment)

@router.get("/", response_model=List[schemas.PaymentResponse])
def read_payments(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_payments(db, skip=skip, limit=limit)

@router.get("/{payment_id}", response_model=schemas.PaymentResponse)
def read_payment(payment_id: int, db: Session = Depends(get_db)):
    return service.get_payment_by_id(db, payment_id)

@router.put("/{payment_id}", response_model=schemas.PaymentResponse)
def update_payment(payment_id: int, payment: schemas.PaymentUpdate, db: Session = Depends(get_db)):
    return service.update_payment(db, payment_id, payment)

@router.delete("/{payment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_payment(payment_id: int, db: Session = Depends(get_db)):
    service.delete_payment(db, payment_id)
    return None