from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel

# BuildPart Schemas 

class BuildPartBase(BaseModel):
    part_id: int
    selected_pricing_id: Optional[int] = None
    quantity: int = 1


class BuildPartCreate(BuildPartBase):
    """Schema for creating a BuildPart entry."""
    pass


class BuildPartOut(BuildPartBase):
    """Schema for reading a BuildPart data."""
    id: int

    class Config:
        from_attributes = True   # (Pydantic v2 replacement for orm_mode=True)


# Build Schemas 

class BuildBase(BaseModel):
    name: str
    description: Optional[str] = None


class BuildCreate(BuildBase):
    """Schema for creating a new Build."""
    pass


class BuildOut(BuildBase):
    """Schema for reading Build data with parts."""
    id: int
    created_at: datetime
    updated_at: datetime
    build_parts: List[BuildPartOut] = []

    class Config:
        from_attributes = True

class AddComponentRequest(BaseModel):
    """Schema for adding a component to a build"""
    part_id: int
    selected_pricing_id: Optional[int] = None