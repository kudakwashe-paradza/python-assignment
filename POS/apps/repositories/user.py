from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.user import User
from apps.schemas.user import UserCreate, UserUpdate


def get_all_users(db: Session, skip: int = 0, limit: int = 100) -> List[User]:
    """Retrieve a list of all users."""
    return db.query(User).offset(skip).limit(limit).all()


def get_user_by_id(db: Session, user_id: int) -> User:
    """Retrieve a single user by primary key ID."""
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with ID {user_id} not found."
        )
    return user


def get_user_by_employee_code(db: Session, employee_code: str) -> Optional[User]:
    """Retrieve a user by unique employee code."""
    return db.query(User).filter(User.employee_code == employee_code).first()


def create_user(db: Session, user_data: UserCreate) -> User:
    """Create a new user/cashier account."""
    existing_user = get_user_by_employee_code(db, user_data.employee_code)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Employee code '{user_data.employee_code}' is already registered."
        )

    db_user = User(**user_data.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_data: UserUpdate) -> User:
    """Update an existing user account."""
    db_user = get_user_by_id(db, user_id)
    update_dict = user_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)
    return db_user


def delete_user(db: Session, user_id: int) -> bool:
    """Delete a user account."""
    db_user = get_user_by_id(db, user_id)
    db.delete(db_user)
    db.commit()
    return True