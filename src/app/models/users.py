"""User model.

This module defines the User database model.
"""

# Imports SQLAlchemy components
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

# Import the Base class from the database file
from app.core.database import Base


class User(Base):
    """Defines the structure of the 'users' table in the database."""

    # Table name in the database
    __tablename__ = "users"

    # Primary key column: unique ID for each user
    id = Column(Integer, primary_key=True, index=True)

    # Email column: must be unique
    email = Column(String, unique=True, index=True, nullable=False)

    # Password column: stores the user's password
    hashed_password = Column(String, nullable=False)

