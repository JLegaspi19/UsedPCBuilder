"""
FAST API Initialization
"""
from fastapi import FastAPI
from app.core.database import Base, engine
from app.core.settings import settings
from app.api.v1.routes import api_router  # Import from new location

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="Website that allows you to curate a custom Gaming PC parts list with both new and used parts."
)

# Include the parent router with /api/v1 prefix
app.include_router(api_router)

@app.get("/")
def root():
    return {"message": "API is now running!"}