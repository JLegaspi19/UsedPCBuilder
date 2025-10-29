"""User routes.

Defines API endpoints for user registration, login, and profile access
for the Used PC Builder website.
"""

from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.auth import create_access_token
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.users import User
from app.schemas.users import Token, UserCreate
from app.schemas.users import User as UserSchema
from app.services.users import user_service

api_router = APIRouter(
    prefix="/user",
    tags=["User"],
)


@api_router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
def register(
    user: UserCreate,
    db: Annotated[Session, Depends(get_db)],
) -> User:
    """Register a new user."""
    return user_service.create(db=db, user=user)


@api_router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Annotated[Session, Depends(get_db)]) -> User:
    return user_service.create(db=db, user=user)

@api_router.post("/login", response_model=Token)
def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: Annotated[Session, Depends(get_db)]) -> Token:
    user = user_service.authenticate(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": user.email})
    return Token(access_token=access_token, token_type="bearer")



@api_router.get("/me", response_model=UserSchema)
def read_users_me(
    current_user: Annotated[User, Depends(get_current_user)],
) -> User:
    """Return the current authenticated user."""
    return current_user
