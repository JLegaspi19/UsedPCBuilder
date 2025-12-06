"""
FAST API Initialization
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine
from app.core.settings import settings
from app.routes import parts
from app.routes import build_list
from app.routes import user

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description="Website that allows you to curate a custom Gaming PC parts list with both new and used parts."
)

app.include_router(parts.router)
app.include_router(build_list.router)
app.include_router(user.router)

@app.get("/")
def root():
    return {"message": "API is now running!"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)