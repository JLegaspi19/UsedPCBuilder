"""
App Settings and API Title
"""
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    
    # Database
    database_url: str = "sqlite:///./pc_builder.db"
    
    # API
    api_title: str = "Used PC Builder API"
    api_version: str = "1.0.0"

    secret_key: str = Field(
        default="your_secret_key",
        description="The secret key for JWT",
    )

    algorithm: str = Field(
        default="HS256",
        description="The algorithm used for JWT",
    )

    access_token_expire_minutes: int = Field(
        default=30,
        description="Access token expiration time in minutes",
    )

settings = Settings()