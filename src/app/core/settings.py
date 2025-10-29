"""
App Settings and API Title
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    
    # Database
    database_url: str = "sqlite:///./pc_builder.db"
    
    # API
    api_title: str = "Used PC Builder API"
    api_version: str = "1.0.0"

settings = Settings()