"""User repository.

This module handles database operations for user data
in the Used PC Builder website.
"""

from sqlalchemy.orm import Session
from app.models.users import User
from app.schemas.users import UserCreate


class UserRepository:
    """Repository layer for accessing and managing users information"""

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        """
        Retrieve a user by their email address
        

        Args:
            db: Active database session
            email: User email address

        Returns:
            User | None: The user object if found, otherwise None
        """
        return db.query(User).filter(User.email == email).first()

    @staticmethod
    def get_by_id(db: Session, user_id: int) -> User | None:
        """
        Retrieve a user by their ID

        Args:
            db: Active database
            user_id: user ID

        Returns:
            User | None: The user object if found if not otherwise None
        """
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def create(db: Session, user: UserCreate, hashed_password: str) -> User:
        """
        Create a new user in the database.
        When a user signs up on the Used PC Builder website,
        their password is hashed and stored securely to make sure no one can acces it

        Returns:
            User: The newly created user object
        """
        db_user = User(
            email=user.email,
            hashed_password=hashed_password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def update(db: Session, db_user: User) -> User:
        """
        Update user information 
        Could be used when a user updates their profile.

        Args:
            db: Active database session
            db_user: The user object with modified fields

        Returns:
            User: The updated user object
        """
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def delete(db: Session, db_user: User) -> None:
        """
        Delete a user account from the database.
        Used if a user decides to remove their account.
        
        """
        db.delete(db_user)
        db.commit()
