from sqlalchemy import text
from typing import Annotated
from fastapi import Depends, FastAPI
from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
app = FastAPI(title=settings.app_name)
@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API!"}
@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))  
    return {"status": "ok", "database": "ok"}
@app.get("/about")
async def about():
    return {"app": "Job Tracker", "version": "1.0.0", "description": "This is a Job Tracker API built with FastAPI."}