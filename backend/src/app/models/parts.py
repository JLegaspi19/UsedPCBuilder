"""
SQL Model to add parts in DB. We are basically creating the template/table for the parts database. 
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, JSON, DateTime, ForeignKey, Enum
from sqlalchemy.orm import declarative_base, relationship
import enum

Base = declarative_base()


class PartCategory(str, enum.Enum):
    CPU = "cpu"
    GPU = "gpu"
    MOTHERBOARD = "motherboard"
    RAM = "ram"
    STORAGE = "storage"
    PSU = "psu"
    CASE = "case"
    COOLER = "cooler"

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, str):
            return None
        normalized = value.strip().lower()
        for member in cls:
            if member.value == normalized:
                return member
        return None

class PriceCondition(str, enum.Enum):
    """Enum for price conditions"""
    NEW = "new"
    USED = "used"
    REFURBISHED = "refurbished"


class Part(Base):
    """Main parts table - stores all PC components"""
    __tablename__ = 'parts'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    manufacturer = Column(String(100), nullable=False)
    category = Column(
    Enum(
        PartCategory,
        values_callable=lambda enum_cls: [e.value for e in enum_cls],
        native_enum=False,
    ),
    nullable=False
)
    
    # Store component-specific specs as JSON for flexibility
    # CPU: {"socket": "AM5", "tdp_watts": 120, "integrated_graphics": True}
    # GPU: {"tdp_watts": 250, "length_mm": 305, "pcie_slots": 2.5}
    # Motherboard: {"socket": "AM5", "ram_type": "DDR5", "max_ram_speed": 5600, "form_factor": "ATX"}
    specs = Column(JSON, nullable=False, default=dict)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    pricing = relationship("Pricing", back_populates="part", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Part(id={self.id}, name='{self.name}', category='{self.category.value}')>"


class Pricing(Base):
    """Pricing data for parts - supports multiple prices per part"""
    __tablename__ = 'pricing'
    
    id = Column(Integer, primary_key=True)
    part_id = Column(Integer, ForeignKey('parts.id'), nullable=False)
    
    source = Column(String(100), nullable=False)
    condition = Column(
    Enum(
        PriceCondition,
        values_callable=lambda enum_cls: [e.value for e in enum_cls],
        native_enum=False,
    ),
    nullable=False
)
    price = Column(Float, nullable=False)
    url = Column(String(500))
    
    fetched_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    part = relationship("Part", back_populates="pricing")
    
    def __repr__(self):
        return f"<Pricing(part_id={self.part_id}, price=${self.price}, condition='{self.condition.value}')>"
