"""
Parts Repo. Routes will call repo functions.
"""
from sqlalchemy.orm import Session
from app.models.parts import Part
from typing import List, Optional

# Return all parts in DB
def get_all_parts(db: Session) -> List[Part]:
    return db.query(Part).all()

# Return Part by ID
def get_part_by_id(db: Session, part_id: int) -> Optional[Part]:
    return db.query(Part).filter(Part.id == part_id).first()

# Return all parts in specific category
def get_parts_by_category(db: Session, category: str) -> List[Part]:
    return db.query(Part).filter(Part.category == category).all()