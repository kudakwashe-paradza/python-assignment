from sqlalchemy.orm import Session
from apps.models import customer as models
from apps.schemas import customer as schemas
from fastapi import HTTPException, status

def get_customers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Customer).offset(skip).limit(limit).all()

def get_customer_by_id(db: Session, customer_id: int):
    customer = db.query(models.Customer).filter(models.Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer

def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def update_customer(db: Session, customer_id: int, customer_data: schemas.CustomerUpdate):
    db_customer = get_customer_by_id(db, customer_id)
    update_dict = customer_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_customer, key, value)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def delete_customer(db: Session, customer_id: int):
    db_customer = get_customer_by_id(db, customer_id)
    db.delete(db_customer)
    db.commit()
    return True