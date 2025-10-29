"""
Service layer for user operations (uses repository + auth helpers).
"""
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repository.users import UserRepository
from app.schemas.users import UserCreate
from app.core.auth import get_password_hash, verify_password
from app.models.users import User

class UserService:
    def create(self, db: Session, user: UserCreate) -> User:
        if UserRepository.get_by_email(db, user.email):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
        db_user = User(email=user.email, hashed_password=get_password_hash(user.password))
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    def authenticate(self, db: Session, email: str, password: str) -> User | None:
        db_user = UserRepository.get_by_email(db, email)
        if not db_user:
            return None
        if not verify_password(password, db_user.hashed_password):
            return None
        return db_user

user_service = UserService()
