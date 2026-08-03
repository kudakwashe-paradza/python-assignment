from sqlalchemy.orm import Session
from apps.models import product as models, category as cat_models, supplier as sup_models
from apps.schemas import product as schemas
from fastapi import HTTPException, status

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def get_product_by_id(db: Session, product_id: int):
    product = db.query(models.Product).filter(models.Product.product_id == product_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

def create_product(db: Session, product: schemas.ProductCreate):
    if not db.query(cat_models.Category).filter(cat_models.Category.category_id == product.category_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced category_id does not exist.")
    if not db.query(sup_models.Supplier).filter(sup_models.Supplier.supplier_id == product.supplier_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced supplier_id does not exist.")

    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product(db: Session, product_id: int, product_data: schemas.ProductUpdate):
    db_product = get_product_by_id(db, product_id)
    update_dict = product_data.model_dump(exclude_unset=True)

    if "category_id" in update_dict:
        if not db.query(cat_models.Category).filter(cat_models.Category.category_id == update_dict["category_id"]).first():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced category_id does not exist.")
    if "supplier_id" in update_dict:
        if not db.query(sup_models.Supplier).filter(sup_models.Supplier.supplier_id == update_dict["supplier_id"]).first():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Referenced supplier_id does not exist.")

    for key, value in update_dict.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = get_product_by_id(db, product_id)
    db.delete(db_product)
    db.commit()
    return True