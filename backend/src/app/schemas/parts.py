from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

# Validation for category
class PartCategoryEnum(str, Enum):
    CPU = "cpu"
    GPU = "gpu"
    MOTHERBOARD = "motherboard"
    RAM = "ram"
    STORAGE = "storage"
    PSU = "psu"
    CASE = "case"
    COOLER = "cooler"

# Base Schema for all parts
class PartBase(BaseModel):
    name: str
    manufacturer: str
    category: PartCategoryEnum
    specs: dict

# Schema to return parts when called 
class PartResponse(PartBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True