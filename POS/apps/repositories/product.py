from sqlalchemy.orm import Session
from models.product import Product


class ProductRepository:
    def __init__(self):
        self.model=Product
        
    def get(db:session,id:int):
        return db.get(product,id)
    
    def get_all(db:session):
            return db.query(product).all()
        
    def create(self,db: Session, db_abj:Product,data:dict):
        product = product (**db)
        db.commit()
        db.refresh(product)
        return product
    
    
    def update(self,db: Session, db_abj:Product,data:dict):
        for field, value in data.items():
            setattr(db_abj,field,value)
        db.commit()
        db.refresh(db_abj)
        return db_abj
    
    def delete(self,db: Session, db_abj:Product):
        db.delete(db_abj)
        db.commit()
        
        
product_repository=ProductRepository()
        