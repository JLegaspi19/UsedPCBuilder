from datetime import datetime
from pydantic import BaseModel

# Pricing Schema needed for JSON output of build_list
class PricingOut(BaseModel):
    """Schema for pricing data."""
    id: int
    source: str
    condition: str
    price: float
    url: str | None = None
    
    class Config:
        from_attributes = True


# Part Schema - needed for JSON output of build_list
class PartOut(BaseModel):
    """Schema for part data."""
    id: int
    name: str
    manufacturer: str
    category: str
    specs: dict
    
    pricing: list[PricingOut] = [] # output price when getting part

    class Config:
        from_attributes = True

# BuildPart Schemas 

class BuildPartBase(BaseModel):
    part_id: int
    selected_pricing_id: int | None = None

class BuildPartCreate(BuildPartBase):
    """Schema for creating a BuildPart entry."""
    pass

# Schema allows full JSON of all parts in a build to be outputted, not just part ID
class BuildPartOut(BuildPartBase):
    """Schema for reading a BuildPart data."""
    id: int
    part: PartOut
    selected_pricing: PricingOut | None = None
    quantity: int

    class Config:
        from_attributes = True   # (Pydantic v2 replacement for orm_mode=True)


# Build Schemas 

class BuildBase(BaseModel):
    name: str
    description: str | None = None

class BuildCreate(BuildBase):
    """Schema for creating a new Build."""
    pass

class BuildOut(BuildBase):
    """Schema for reading Build data with parts."""
    id: int
    created_at: datetime
    updated_at: datetime
    build_parts: list[BuildPartOut] = []

    class Config:
        from_attributes = True

class AddComponentRequest(BaseModel):
    """Schema for adding a component to a build"""
    part_id: int
    selected_pricing_id: int | None = None

class BuildUpdate(BaseModel):
    """Schema for updating a build."""
    name: str | None = None
    description: str | None = None