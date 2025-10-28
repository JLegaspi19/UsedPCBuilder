"""User model.

Defines how user data is stored in the database.
"""

from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    """User database table structure."""

    __tablename__ = "users"  # Name of the table in the database

    # Primary key, a unique ID for each user
    id = Column(Integer, primary_key=True, index=True)

    # User’s email, must be unique so no two users can register with the same one
    email = Column(String, unique=True, index=True, nullable=False)

    # Encrypted password 
    hashed_password = Column(String, nullable=False)

    # Links this user to other tables in the database
    # 'Category' and 'Transaction' tables must have 'user' relationship back to this one
    categories = relationship("Category", back_populates="user")
    transactions = relationship("Transaction", back_populates="user")

    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}')>"
