"""User schemas.

Defines how user data is validated and sent between frontend and backend.
"""

from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    """Shared user fields used in multiple schemas."""
    email: EmailStr  # Ensures email format is valid


class UserCreate(UserBase):
    """Used when creating a new user (signup form)."""
    password: str  # Plaintext on input, hashed before storing in DB


class User(UserBase):
    """Used when sending user data back to frontend."""
    id: int  # Database-generated user ID

    # Tells Pydantic it can read SQLAlchemy models directly
    model_config = {"from_attributes": True}


class Token(BaseModel):
    """Used for returning authentication tokens after login."""
    access_token: str  # The actual JWT or access key
    token_type: str    # Usually "bearer" for standard API auth
