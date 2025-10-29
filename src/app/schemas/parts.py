from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

# Validation for category
class PartCategoryEnum(str, Enum):
    CPU = "CPU"
    GPU = "GPU"
    MOTHERBOARD = "Motherboard"
    RAM = "RAM"
    STORAGE = "Storage"
    PSU = "PSU"
    CASE = "CASE"
    COOLER = "Cooler"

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