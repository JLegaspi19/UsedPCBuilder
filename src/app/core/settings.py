"""
Application settings and configuration
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # Database
    database_url: str = "sqlite:///./pc_builder.db"
    
    # API
    api_title: str = "PC Part Picker API"
    api_version: str = "1.0.0"


# Create settings instance
settings = Settings()