"""
API routes for Parts
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from enum import Enum

from app.core.database import get_db
from app.repository import parts as part_repository

class PartCategoryEnum(str, Enum):
    CPU = "CPU"
    GPU = "GPU"
    MOTHERBOARD = "MOTHERBOARD"
    RAM = "RAM"
    STORAGE = "STORAGE"
    PSU = "PSU"
    CASE = "CASE"
    COOLER = "COOLER"

router = APIRouter(
    prefix="/parts",
    tags=["parts"]
)

# Route to get all Parts
@router.get("/")
def get_all_parts(db: Session = Depends(get_db)):
    """Return all parts in DB"""
    parts = part_repository.get_all_parts(db)
    return parts


# Route to get Specfic Part by ID
@router.get("/{part_id}")
def get_part_by_id(part_id: int, db: Session = Depends(get_db)):
    """Find specific part via ID (1, 2, 3, 4, 5)"""
    part = part_repository.get_part_by_id(db, part_id)
    
    if not part:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Part with id {part_id} not found or not in database"
        )
    
    return part

# Route to get all parts from a certain category
@router.get("/category/{category}")
def get_parts_by_category(category: PartCategoryEnum, db: Session = Depends(get_db)):
    part = part_repository.get_parts_by_category(db, category)
    return part