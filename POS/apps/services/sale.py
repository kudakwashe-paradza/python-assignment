from sqlalchemy.orm import Session
from apps.models import sale as sale_models, customer as cust_models, user as user_models
from apps.schemas import sale as schemas
from fastapi import HTTPException, status

def get_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(sale_models.Sale).offset(skip).limit(limit).all()

def get_sale_by_id(db: Session, sale_id: int):
    sale = db.query(sale_models.Sale).filter(sale_models.Sale.sale_id == sale_id).first()
    if not sale:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sale transaction not found")
    return sale

def create_sale(db: Session, sale_data: schemas.SaleCreate):
    # Foreign Key Validation
    if not db.query(cust_models.Customer).filter(cust_models.Customer.customer_id == sale_data.customer_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced customer_id does not exist")
    if not db.query(user_models.User).filter(user_models.User.user_id == sale_data.user_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced user_id does not exist")

    db_sale = sale_models.Sale(**sale_data.model_dump())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def update_sale(db: Session, sale_id: int, sale_data: schemas.SaleUpdate):
    db_sale = get_sale_by_id(db, sale_id)
    update_dict = sale_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_sale, key, value)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def delete_sale(db: Session, sale_id: int):
    db_sale = get_sale_by_id(db, sale_id)
    db.delete(db_sale)
    db.commit()
    return True