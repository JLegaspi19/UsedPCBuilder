"""
API routes for Parts
"""
from typing import Annotated
from enum import Enum
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.repository.parts import PartsRepository
from app.models.parts import PartCategory  # import the str-enum



class PartCategoryEnum(str, Enum):
    """Enum for part categories."""
    CPU = "cpu"
    GPU = "gpu"
    MOTHERBOARD = "motherboard"
    RAM = "ram"
    STORAGE = "storage"
    PSU = "psu"
    CASE = "case"
    COOLER = "cooler"


router = APIRouter(
    prefix="/parts",
    tags=["parts"]
)


@router.get("/")
def get_all_parts(
    db: Annotated[Session, Depends(get_db)],
):
    """
    Return all parts in database.
    
    Args:
        db: Database session
        
    Returns:
        List of all parts
    """
    parts = PartsRepository.get_all_parts(db)
    return parts


@router.get("/{part_id}")
def get_part_by_id(
    part_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    """
    Find specific part by ID.
    
    Args:
        part_id: ID of the part to retrieve
        db: Database session
        
    Returns:
        Part: The requested part
        
    Raises:
        Error If part with given ID is not found
    """
    part = PartsRepository.get_part_by_id(db, part_id)
    
    if not part:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Part with id {part_id} not found or not in database"
        )
    
    return part


@router.get("/category/{category}")
def get_parts_by_category(
    category: PartCategory,
    db: Annotated[Session, Depends(get_db)],
):
    """
    Get all parts from a specific category.
    
    Args:
        category: Category of parts to retrieve (CPU, GPU, etc.)
        db: Database session
        
    Returns:
        List of parts in the specific category
    """
    parts = PartsRepository.get_parts_by_category(db, category)
    return parts