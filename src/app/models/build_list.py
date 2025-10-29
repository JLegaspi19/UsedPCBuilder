"""
Build and BuildPart models
"""

# Imports the necessary libraries
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.models.parts import Base # Import from py


class Build(Base):
    """Represents a user’s full PC build or configuration."""
    
    __tablename__ = 'builds'  # The table name in the database

    # Primary key for each build entry
    id = Column(Integer, primary_key=True)

    # Build name
    name = Column(String(255), nullable=False)

    # detailed description of the build
    description = Column(String(1000))

    # Automatically set timestamps for creation and last update
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship with BuildPart
    # Cascade ensures that if a build is deleted, all its BuildPart links are deleted too
    build_parts = relationship("BuildPart", back_populates="build", cascade="all, delete-orphan")

    def __repr__(self):
        """Readable representation for debugging/logging."""
        return f"<Build(id={self.id}, name='{self.name}')>"


class BuildPart(Base):
    """Junction (association) table linking a Build to its Parts and selected pricing."""
    
    __tablename__ = 'build_parts'  # The table name in the database

    # Primary key for each build part entry
    id = Column(Integer, primary_key=True)

    # Foreign key to the parent Build 
    build_id = Column(Integer, ForeignKey('builds.id'), nullable=False)

    # Foreign key linking to a specific Part 
    part_id = Column(Integer, ForeignKey('parts.id'), nullable=False)

    # Optional foreign key to the specific pricing entry chosen by the user
    selected_pricing_id = Column(Integer, ForeignKey('pricing.id'))

    # Quantity of that part (default = 1)
    quantity = Column(Integer, default=1)

    # Relationships to other tables
    build = relationship("Build", back_populates="build_parts")         # Link to parent Build
    part = relationship("Part", back_populates="build_parts")           # Link to the chosen Part
    selected_pricing = relationship("Pricing", back_populates="selected_pricing")  # Link to Pricing table

    def __repr__(self):
        """Readable representation for debugging/logging."""
        return f"<BuildPart(build_id={self.build_id}, part_id={self.part_id})>"
