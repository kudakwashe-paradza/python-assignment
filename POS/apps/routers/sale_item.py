from typing import List
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from apps.schemas import sale_item as schemas
from apps.services import sale_item as service

router = APIRouter(prefix="/sale-items", tags=["Sale Items"])

@router.post("/", response_model=schemas.SaleItemResponse, status_code=status.HTTP_201_CREATED)
def create_sale_item(item: schemas.SaleItemCreate, db: Session = Depends(get_db)):
    return service.create_sale_item(db, item)

@router.get("/", response_model=List[schemas.SaleItemResponse])
def read_sale_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_sale_items(db, skip=skip, limit=limit)

@router.get("/{sale_item_id}", response_model=schemas.SaleItemResponse)
def read_sale_item(sale_item_id: int, db: Session = Depends(get_db)):
    return service.get_sale_item_by_id(db, sale_item_id)

@router.put("/{sale_item_id}", response_model=schemas.SaleItemResponse)
def update_sale_item(sale_item_id: int, item: schemas.SaleItemUpdate, db: Session = Depends(get_db)):
    return service.update_sale_item(db, sale_item_id, item)

@router.delete("/{sale_item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_sale_item(sale_item_id: int, db: Session = Depends(get_db)):
    service.delete_sale_item(db, sale_item_id)
    return None