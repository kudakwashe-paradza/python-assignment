from uuid import UUID
from sqlalchemy.orm import Session
from apps.models import user as models
from apps.schemas import user as schemas
from fastapi import HTTPException, status

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def get_user_by_id(db: Session, user_id: UUID):
    db_user = db.query(models.User).filter(models.User.user_id == str(user_id)).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return db_user

def create_user(db: Session, user_data: schemas.UserCreate):
    db_user = models.User(**user_data.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: UUID, user_data: schemas.UserUpdate):
    db_user = get_user_by_id(db, user_id)
    update_dict = user_data.model_dump(exclude_unset=True)
    
    for key, value in update_dict.items():
        setattr(db_user, key, value)
        
    db.commit()
    db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: UUID):
    db_user = get_user_by_id(db, user_id)
    db.delete(db_user)
    db.commit()
    return True