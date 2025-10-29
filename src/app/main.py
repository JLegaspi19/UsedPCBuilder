"""
FAST API Initialization
"""
from fastapi import FastAPI
from app.core.database import Base, engine
from app.core.settings import settings
from app.routes import parts                

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="Website that allows you to curate a custom Gaming PC parts list with both new and used parts."
)

app.include_router(parts.router)

@app.get("/")
def root():
    return {"message": "API is now running!"}