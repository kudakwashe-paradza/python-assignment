from typing import List
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from apps.models.category import Category
from apps.schemas.category import CategoryCreate, CategoryUpdate


def get_all_categories(db: Session, skip: int = 0, limit: int = 100) -> List[Category]:
    """Retrieve a paginated list of categories."""
    return db.query(Category).offset(skip).limit(limit).all()


def get_category_by_id(db: Session, category_id: int) -> Category:
    """Retrieve a single category by primary key ID."""
    category = db.query(Category).filter(Category.category_id == category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category with ID {category_id} not found."
        )
    return category


def create_category(db: Session, category_data: CategoryCreate) -> Category:
    """Create a new category."""

    existing_category = db.query(Category).filter(
        Category.category_name == category_data.category_name
    ).first()
    if existing_category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Category '{category_data.category_name}' already exists."
        )

    db_category = Category(**category_data.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category


def update_category(db: Session, category_id: int, category_data: CategoryUpdate) -> Category:
    """Update an existing category."""
    db_category = get_category_by_id(db, category_id)
    update_dict = category_data.model_dump(exclude_unset=True)

    for key, value in update_dict.items():
        setattr(db_category, key, value)

    db.commit()
    db.refresh(db_category)
    return db_category


def delete_category(db: Session, category_id: int) -> bool:
    """Delete a category by ID."""
    db_category = get_category_by_id(db, category_id)
    db.delete(db_category)
    db.commit()
    return True