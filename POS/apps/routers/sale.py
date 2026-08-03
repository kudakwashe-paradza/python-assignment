from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from apps.schemas import sale as schemas
from apps.services import sale as service

router = APIRouter(prefix="/sales", tags=["Sales"])

@router.post("/", response_model=schemas.SaleResponse, status_code=status.HTTP_201_CREATED)
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    return service.create_sale(db, sale)

@router.get("/", response_model=List[schemas.SaleResponse])
def read_sales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_sales(db, skip=skip, limit=limit)

@router.get("/{sale_id}", response_model=schemas.SaleResponse)
def read_sale(sale_id: int, db: Session = Depends(get_db)):
    return service.get_sale_by_id(db, sale_id)

@router.put("/{sale_id}", response_model=schemas.SaleResponse)
def update_sale(sale_id: int, sale: schemas.SaleUpdate, db: Session = Depends(get_db)):
    return service.update_sale(db, sale_id, sale)

@router.delete("/{sale_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale(sale_id: int, db: Session = Depends(get_db)):
    service.delete_sale(db, sale_id)
    return None