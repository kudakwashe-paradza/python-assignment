from sqlalchemy.orm import Session
from apps.models import sale_item as models, sale as sale_models, product as prod_models
from apps.schemas import sale_item as schemas
from fastapi import HTTPException, status

def get_sale_items(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.SaleItem).offset(skip).limit(limit).all()

def get_sale_item_by_id(db: Session, sale_item_id: int):
    item = db.query(models.SaleItem).filter(models.SaleItem.sale_item_id == sale_item_id).first()
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sale item not found")
    return item

def create_sale_item(db: Session, item_data: schemas.SaleItemCreate):
    if not db.query(sale_models.Sale).filter(sale_models.Sale.sale_id == item_data.sale_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced sale_id does not exist.")

    product = db.query(prod_models.Product).filter(prod_models.Product.product_id == item_data.product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced product_id does not exist.")

    if product.stock_quantity < item_data.quantity_sold:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Insufficient product stock available.")

    # Deduct stock when adding item to sale
    product.stock_quantity -= item_data.quantity_sold

    db_item = models.SaleItem(**item_data.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_sale_item(db: Session, sale_item_id: int, item_data: schemas.SaleItemUpdate):
    db_item = get_sale_item_by_id(db, sale_item_id)
    for key, value in item_data.model_dump(exclude_unset=True).items():
        setattr(db_item, key, value)
    db.commit()
    db.refresh(db_item)
    return db_item

def delete_sale_item(db: Session, sale_item_id: int):
    db_item = get_sale_item_by_id(db, sale_item_id)
    db.delete(db_item)
    db.commit()
    return True